"""Telas do app: ciclo em andamento, fim de ciclo e histórico.

As funções aqui só montam controles do Flet — quem decide o que mostrar é o
`main.py`, a partir do estado do `PomodoroTimer`.
"""

from dataclasses import dataclass

import flet as ft

from . import componentes, tema

# Ícone do botão principal de cada estado na tela de fim de ciclo.
_ICONE_DO_ESTADO = {
    "Foco": ft.Icons.PLAY_ARROW_ROUNDED,
    "Pausa Curta": ft.Icons.LOCAL_CAFE_ROUNDED,
    "Pausa Longa": ft.Icons.BEDTIME_ROUNDED,
}


@dataclass
class TelaCiclo:
    """Tela do ciclo + os controles que o `main.py` atualiza a cada segundo.

    Guardar as referências aqui evita reconstruir a tela inteira a cada
    tique: basta alterar `tempo.value` e chamar `page.update()`.
    """

    conteudo: ft.Control
    tempo: ft.Text
    legenda: ft.Text
    contador: ft.Text
    rotulo_botao: ft.Text
    icone_botao: ft.Icon


def construir_tela_ciclo(estado: str, on_principal, on_reiniciar, on_historico) -> TelaCiclo:
    """Monta a tela de um ciclo (Foco, Pausa Curta ou Pausa Longa).

    A mesma tela serve para as três fases: o que muda é o estilo devolvido
    por `tema.estilo_de()`.
    """
    estilo = tema.estilo_de(estado)

    tempo = ft.Text(
        "00:00",
        size=64,
        weight=ft.FontWeight.W_700,
        color=tema.TEXTO,
        style=ft.TextStyle(letter_spacing=2),
    )
    legenda = ft.Text(
        estilo.convite,
        size=14,
        color=tema.TEXTO_SUAVE,
        text_align=ft.TextAlign.CENTER,
    )
    contador = ft.Text("", size=14, color=tema.TEXTO_SUAVE)

    rotulo = componentes.rotulo_botao("Iniciar")
    icone = ft.Icon(ft.Icons.PLAY_ARROW_ROUNDED, size=22, color=tema.BRANCO)

    cartao_tempo = componentes.cartao(
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
            tight=True,
            controls=[
                componentes.etiqueta(estilo.rotulo, estilo.etiqueta),
                tempo,
                legenda,
            ],
        )
    )

    conteudo = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=0,
        tight=True,
        controls=[
            componentes.tomate(132, estilo.expressao),
            ft.Container(height=18),
            ft.Text("Pomodoro", size=30, weight=ft.FontWeight.W_700, color=tema.TEXTO),
            ft.Container(height=4),
            contador,
            ft.Container(height=24),
            cartao_tempo,
            ft.Container(height=26),
            componentes.botao_principal(
                rotulo,
                on_click=on_principal,
                icone=icone,
                cor=estilo.acento,
                cor_desabilitada=estilo.acento_claro,
            ),
            ft.Container(height=10),
            componentes.botao_secundario(
                "Reiniciar",
                on_click=on_reiniciar,
                icone=ft.Icons.REFRESH_ROUNDED,
                cor=estilo.acento,
            ),
            ft.Container(height=4),
            componentes.link("Ver histórico", on_click=on_historico, icone=ft.Icons.HISTORY_ROUNDED),
        ],
    )

    return TelaCiclo(
        conteudo=conteudo,
        tempo=tempo,
        legenda=legenda,
        contador=contador,
        rotulo_botao=rotulo,
        icone_botao=icone,
    )


def construir_tela_final(
    estado_concluido: str,
    proximo_estado: str,
    minutos_do_proximo: int,
    resumo: str,
    on_continuar,
    on_historico,
) -> ft.Control:
    """Monta a tela exibida quando o tempo de um ciclo chega a 00:00.

    Args:
        estado_concluido: fase que acabou de terminar.
        proximo_estado: fase que o timer já assumiu depois da transição.
        minutos_do_proximo: duração da próxima fase, em minutos.
        resumo: linha de apoio do cartão (ex.: "3 ciclos concluídos hoje").
    """
    estilo = tema.estilo_de(proximo_estado)
    era_foco = estado_concluido == "Foco"

    titulo = "Tempo esgotado!" if era_foco else "Pausa encerrada!"
    subtitulo = (
        "Levante, respire e beba água\nantes de voltar ao próximo ciclo."
        if era_foco
        else "Descanso feito.\nHora de voltar para o foco."
    )
    destaque = "Ciclo de foco concluído" if era_foco else f"{tema.estilo_de(estado_concluido).rotulo} concluída"

    if proximo_estado == "Foco":
        acao = "Voltar ao foco"
    else:
        acao = f"Iniciar pausa de {minutos_do_proximo} min"

    selo = ft.Container(
        content=ft.Icon(ft.Icons.CHECK_ROUNDED, size=26, color=tema.BRANCO),
        width=48,
        height=48,
        bgcolor=estilo.acento,
        border_radius=ft.BorderRadius.all(999),
        alignment=ft.Alignment.CENTER,
    )

    cartao_resumo = componentes.cartao(
        ft.Row(
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                selo,
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(destaque, size=16, weight=ft.FontWeight.W_600, color=tema.TEXTO),
                        ft.Text(resumo, size=13, color=tema.TEXTO_SUAVE),
                    ],
                ),
            ],
        )
    )

    return ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=0,
        tight=True,
        controls=[
            componentes.tomate(132, "feliz"),
            ft.Container(height=18),
            ft.Text(titulo, size=30, weight=ft.FontWeight.W_700, color=tema.TEXTO),
            ft.Container(height=6),
            ft.Text(
                subtitulo,
                size=14,
                color=tema.TEXTO_SUAVE,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=26),
            cartao_resumo,
            ft.Container(height=28),
            componentes.botao_principal(
                componentes.rotulo_botao(acao),
                on_click=on_continuar,
                icone=ft.Icon(
                    _ICONE_DO_ESTADO.get(proximo_estado, ft.Icons.PLAY_ARROW_ROUNDED),
                    size=22,
                    color=tema.BRANCO,
                ),
                cor=estilo.acento,
                cor_desabilitada=estilo.acento_claro,
            ),
            ft.Container(height=4),
            componentes.link("Ver histórico", on_click=on_historico, icone=ft.Icons.HISTORY_ROUNDED),
        ],
    )


def _linha_do_historico(registro: dict) -> ft.Control:
    """Uma linha do histórico, tolerante a registros incompletos."""
    tipo = registro.get("tipo", "Ciclo")
    data_hora = registro.get("data_hora", "sem data")
    numero = registro.get("ciclo_do_dia")

    cor = tema.estilo_de(tipo).acento
    rotulo = f"{tipo} #{numero}" if numero else tipo

    return ft.Row(
        spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=10,
                height=10,
                bgcolor=cor,
                border_radius=ft.BorderRadius.all(999),
            ),
            ft.Column(
                spacing=0,
                tight=True,
                expand=True,
                controls=[
                    ft.Text(rotulo, size=14, weight=ft.FontWeight.W_600, color=tema.TEXTO),
                    ft.Text(data_hora, size=12, color=tema.TEXTO_SUAVE),
                ],
            ),
        ],
    )


def construir_dialogo_historico(registros: list[dict], resumo: str, on_fechar) -> ft.AlertDialog:
    """Modal com os ciclos já salvos em `data/log.json` (mais recentes primeiro)."""
    if registros:
        corpo = ft.Column(
            spacing=14,
            scroll=ft.ScrollMode.AUTO,
            controls=[_linha_do_historico(registro) for registro in reversed(registros)],
        )
    else:
        corpo = ft.Column(
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(height=12),
                componentes.tomate(84, "descansando"),
                ft.Container(height=8),
                ft.Text(
                    "Nenhum ciclo concluído ainda.\nComece um foco de 25 minutos!",
                    size=14,
                    color=tema.TEXTO_SUAVE,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        )

    return ft.AlertDialog(
        modal=True,
        bgcolor=tema.CARTAO,
        shape=ft.RoundedRectangleBorder(radius=tema.RAIO_CARTAO),
        title=ft.Column(
            spacing=2,
            tight=True,
            controls=[
                ft.Text("Histórico", size=20, weight=ft.FontWeight.W_700, color=tema.TEXTO),
                ft.Text(resumo, size=13, color=tema.TEXTO_SUAVE),
            ],
        ),
        content=ft.Container(content=corpo, width=320, height=280),
        actions=[componentes.link("Fechar", on_click=on_fechar)],
        actions_alignment=ft.MainAxisAlignment.END,
    )
