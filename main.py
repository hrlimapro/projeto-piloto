"""Ponto de entrada do Pomodoro Timer (Flet).

Este arquivo é a cola entre as duas metades do projeto:

- `pomodoro.PomodoroTimer` decide o tempo, os estados e os ciclos;
- o pacote `ui` desenha as telas;
- `persistencia` guarda os ciclos concluídos em `data/log.json`.

O `AppPomodoro` só espelha na tela o que o `PomodoroTimer` já sabe: a cada
segundo chama `tick()` e copia o estado para os controles.
"""

import asyncio
from datetime import datetime

import flet as ft

from persistencia import ler_historico
from pomodoro import PomodoroTimer
from ui import tema
from ui.telas import (
    construir_dialogo_historico,
    construir_tela_ciclo,
    construir_tela_final,
)


def contar_ciclos_de_hoje(registros: list[dict]) -> int:
    """Quantos ciclos de foco foram concluídos na data de hoje."""
    hoje = datetime.now().strftime("%d/%m/%Y")
    return sum(
        1
        for registro in registros
        if registro.get("tipo") == "Foco" and registro.get("data_hora", "").startswith(hoje)
    )


def plural(quantidade: int, singular: str, plural_: str) -> str:
    """Concorda o número com a palavra (1 ciclo / 3 ciclos)."""
    return f"{quantidade} {singular if quantidade == 1 else plural_}"


class AppPomodoro:
    """Mantém a tela sincronizada com o estado do `PomodoroTimer`."""

    def __init__(self, page: ft.Page) -> None:
        self.page = page
        self.timer = PomodoroTimer()
        self._loop_ativo = False  # garante uma única contagem rodando (ST01/ST02)
        self.mostrar_ciclo()

    # --- Consultas ao timer ----------------------------------------------
    def _duracao_de(self, estado: str) -> int:
        """Duração total, em segundos, de um estado do timer."""
        duracoes = {
            "Foco": self.timer.tempo_foco,
            "Pausa Curta": self.timer.tempo_pausa_curta,
            "Pausa Longa": self.timer.tempo_pausa_longa,
        }
        return duracoes.get(estado, self.timer.tempo_foco)

    def _texto_do_contador(self) -> str:
        if self.timer.estado_atual == "Foco":
            return f"Ciclo {self.timer.ciclos_completos % 4 + 1} de 4 até a pausa longa"
        return plural(self.timer.ciclos_completos, "ciclo concluído", "ciclos concluídos")

    def _no_comeco(self) -> bool:
        """True quando o relógio ainda está no tempo cheio da fase."""
        return self.timer.tempo_restante == self._duracao_de(self.timer.estado_atual)

    def _rotulo_do_botao(self) -> str:
        if self.timer.rodando:
            return "Pausar"
        # Se o tempo já andou, o ciclo está pausado no meio: é "Retomar".
        return "Iniciar" if self._no_comeco() else "Retomar"

    def _texto_da_legenda(self) -> str:
        estilo = tema.estilo_de(self.timer.estado_atual)
        if self.timer.rodando:
            return estilo.incentivo
        if self._no_comeco():
            return estilo.convite
        return "Contagem pausada. Retome quando quiser."

    # --- Telas ------------------------------------------------------------
    def mostrar_ciclo(self) -> None:
        """Desenha a tela da fase atual (Foco, Pausa Curta ou Pausa Longa)."""
        self.tela = construir_tela_ciclo(
            self.timer.estado_atual,
            on_principal=self.alternar,
            on_reiniciar=self.reiniciar,
            on_historico=self.abrir_historico,
        )
        self._trocar_tela(self.tela.conteudo)
        self._sincronizar()

    def mostrar_fim_de_ciclo(self, estado_concluido: str) -> None:
        """Tela de transição: o tempo zerou e o timer já assumiu a próxima fase."""
        if estado_concluido == "Foco":
            resumo = plural(
                contar_ciclos_de_hoje(ler_historico()),
                "ciclo de foco hoje",
                "ciclos de foco hoje",
            )
        else:
            resumo = f"{self._duracao_de(estado_concluido) // 60} minutos de descanso"

        tela = construir_tela_final(
            estado_concluido=estado_concluido,
            proximo_estado=self.timer.estado_atual,
            minutos_do_proximo=self._duracao_de(self.timer.estado_atual) // 60,
            resumo=resumo,
            on_continuar=self.continuar,
            on_historico=self.abrir_historico,
        )
        self._trocar_tela(tela)

    def _trocar_tela(self, conteudo: ft.Control) -> None:
        self.page.bgcolor = tema.estilo_de(self.timer.estado_atual).fundo
        self.page.controls.clear()
        self.page.add(conteudo)
        self.page.update()

    def _sincronizar(self) -> None:
        """Copia o estado do timer para os controles da tela do ciclo."""
        self.tela.tempo.value = self.timer.get_tempo_formatado()
        self.tela.legenda.value = self._texto_da_legenda()
        self.tela.contador.value = self._texto_do_contador()
        self.tela.rotulo_botao.value = self._rotulo_do_botao()
        self.tela.icone_botao.icon = (
            ft.Icons.PAUSE_ROUNDED if self.timer.rodando else ft.Icons.PLAY_ARROW_ROUNDED
        )
        self.page.update()

    # --- Ações dos botões -------------------------------------------------
    def alternar(self, evento: ft.Event | None = None) -> None:
        """Botão principal: alterna entre iniciar/retomar e pausar."""
        if self.timer.rodando:
            self.timer.pausar()
        else:
            self.timer.iniciar()
            self._garantir_contagem()
        self._sincronizar()

    def reiniciar(self, evento: ft.Event | None = None) -> None:
        """Volta o relógio para o tempo cheio da fase atual."""
        self.timer.resetar()
        self._sincronizar()

    def continuar(self, evento: ft.Event | None = None) -> None:
        """Na tela de fim de ciclo: entra na próxima fase já contando."""
        self.mostrar_ciclo()
        self.timer.iniciar()
        self._garantir_contagem()
        self._sincronizar()

    def abrir_historico(self, evento: ft.Event | None = None) -> None:
        registros = ler_historico()
        resumo = plural(contar_ciclos_de_hoje(registros), "ciclo hoje", "ciclos hoje")
        self.page.show_dialog(
            construir_dialogo_historico(registros, resumo, on_fechar=self.fechar_historico)
        )

    def fechar_historico(self, evento: ft.Event | None = None) -> None:
        self.page.pop_dialog()

    # --- Contagem ---------------------------------------------------------
    def _garantir_contagem(self) -> None:
        """Só existe uma tarefa de contagem viva por vez.

        É o que impede que dez cliques no "Iniciar" façam o relógio andar dez
        vezes mais rápido (cenários ST01 e ST02 do TEST_PLAN).
        """
        if not self._loop_ativo:
            self._loop_ativo = True
            self.page.run_task(self._correr)

    async def _correr(self) -> None:
        try:
            while self.timer.rodando:
                await asyncio.sleep(1)
                estado_anterior = self.timer.estado_atual
                self.timer.tick()

                # O próprio tick() troca de estado quando o tempo zera.
                if self.timer.estado_atual != estado_anterior:
                    self.mostrar_fim_de_ciclo(estado_anterior)
                    return

                self._sincronizar()
        finally:
            self._loop_ativo = False


def main(page: ft.Page) -> None:
    page.title = "Pomodoro Timer"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = tema.FUNDO_FOCO
    page.padding = ft.Padding(left=24, top=24, right=24, bottom=24)
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = tema.LARGURA_JANELA
    page.window.height = tema.ALTURA_JANELA
    page.window.min_width = 380
    page.window.min_height = 700

    AppPomodoro(page)


if __name__ == "__main__":
    ft.run(main)
