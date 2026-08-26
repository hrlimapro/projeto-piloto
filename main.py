"""Ponto de entrada do Pomodoro Timer (Flet).

Por enquanto o app tem apenas duas telas:

1. tela inicial, com o botão que dispara a contagem;
2. tela final, exibida quando o timer chega a 00:00.

A contagem aqui é simples e serve para ligar as duas telas. A máquina de
estados completa (foco / pausa curta / pausa longa), o áudio e a
persistência entram nos próximos dias, conforme o cronograma do README.
"""

import asyncio

import flet as ft

from ui import tema
from ui.telas import construir_tela_final, construir_tela_inicial

MINUTOS_DE_FOCO = 25
DURACAO_FOCO = MINUTOS_DE_FOCO * 60  # troque para 5 durante os testes visuais


def formatar_tempo(segundos: int) -> str:
    """Converte segundos em MM:SS (ex.: 1500 -> '25:00')."""
    minutos, restantes = divmod(max(segundos, 0), 60)
    return f"{minutos:02d}:{restantes:02d}"


class AppPomodoro:
    """Controla qual tela está visível e faz o tempo andar."""

    def __init__(self, page: ft.Page) -> None:
        self.page = page
        self.segundos_restantes = DURACAO_FOCO
        self.rodando = False
        self.mostrar_inicio()

    # --- Navegação entre as telas ----------------------------------------
    def mostrar_inicio(self) -> None:
        self.tela = construir_tela_inicial(MINUTOS_DE_FOCO, on_iniciar=self.iniciar)
        self.tela.tempo.value = formatar_tempo(self.segundos_restantes)
        self._trocar_tela(self.tela.conteudo, tema.FUNDO_FOCO)

    def mostrar_final(self) -> None:
        tela = construir_tela_final(MINUTOS_DE_FOCO, on_novo_ciclo=self.novo_ciclo)
        self._trocar_tela(tela, tema.FUNDO_FINAL)

    def _trocar_tela(self, conteudo: ft.Control, cor_de_fundo: str) -> None:
        self.page.bgcolor = cor_de_fundo
        self.page.controls.clear()
        self.page.add(conteudo)
        self.page.update()

    # --- Contagem ---------------------------------------------------------
    def iniciar(self, evento: ft.Event | None = None) -> None:
        # ST01: cliques repetidos no "Iniciar" não podem acelerar a contagem.
        if self.rodando:
            return

        self.rodando = True
        self.tela.botao.disabled = True
        self.tela.rotulo_botao.value = "Em foco..."
        self.tela.legenda.value = "Mantenha o foco até o fim do ciclo."
        self.page.update()
        self.page.run_task(self._contar)

    async def _contar(self) -> None:
        while self.rodando and self.segundos_restantes > 0:
            await asyncio.sleep(1)
            self.segundos_restantes -= 1
            self.tela.tempo.value = formatar_tempo(self.segundos_restantes)
            self.page.update()

        if self.segundos_restantes <= 0:
            self.rodando = False
            self.mostrar_final()

    def novo_ciclo(self, evento: ft.Event | None = None) -> None:
        self.segundos_restantes = DURACAO_FOCO
        self.rodando = False
        self.mostrar_inicio()


def main(page: ft.Page) -> None:
    page.title = "Pomodoro Timer"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = tema.FUNDO_FOCO
    page.padding = ft.Padding(left=24, top=28, right=24, bottom=28)
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = tema.LARGURA_JANELA
    page.window.height = tema.ALTURA_JANELA
    page.window.min_width = 380
    page.window.min_height = 640

    AppPomodoro(page)


if __name__ == "__main__":
    ft.run(main)
