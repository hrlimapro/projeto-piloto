"""As duas telas do app: início da contagem e fim do timer."""

from dataclasses import dataclass

import flet as ft

from . import componentes, tema


@dataclass
class TelaInicial:
    """Tela inicial + os controles que o `main.py` precisa atualizar.

    Guardar as referências aqui evita reconstruir a tela a cada segundo:
    basta alterar `tempo.value` e chamar `page.update()`.
    """

    conteudo: ft.Control
    tempo: ft.Text
    legenda: ft.Text
    botao: ft.FilledButton
    rotulo_botao: ft.Text


def construir_tela_inicial(minutos: int, on_iniciar) -> TelaInicial:
    """Monta a tela de início da contagem."""
    tempo = ft.Text(
        f"{minutos:02d}:00",
        size=64,
        weight=ft.FontWeight.W_700,
        color=tema.TEXTO,
        style=ft.TextStyle(letter_spacing=2),
    )
    legenda = ft.Text(
        "Pronto para começar?",
        size=14,
        color=tema.TEXTO_SUAVE,
        text_align=ft.TextAlign.CENTER,
    )
    rotulo = componentes.rotulo_botao("Iniciar")
    botao = componentes.botao_principal(
        rotulo, on_click=on_iniciar, icone=ft.Icons.PLAY_ARROW_ROUNDED
    )

    cartao_tempo = componentes.cartao(
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
            tight=True,
            controls=[
                componentes.etiqueta("Foco", tema.AREIA, tema.TEXTO),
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
            componentes.tomate(150),
            ft.Container(height=22),
            ft.Text("Pomodoro", size=30, weight=ft.FontWeight.W_700, color=tema.TEXTO),
            ft.Container(height=4),
            ft.Text(
                f"Um ciclo de {minutos} minutos de foco",
                size=14,
                color=tema.TEXTO_SUAVE,
            ),
            ft.Container(height=28),
            cartao_tempo,
            ft.Container(height=32),
            botao,
        ],
    )

    return TelaInicial(
        conteudo=conteudo,
        tempo=tempo,
        legenda=legenda,
        botao=botao,
        rotulo_botao=rotulo,
    )


def construir_tela_final(minutos: int, on_novo_ciclo) -> ft.Control:
    """Monta a tela exibida quando o timer chega a 00:00."""
    selo = ft.Container(
        content=ft.Icon(ft.Icons.CHECK_ROUNDED, size=26, color=tema.BRANCO),
        width=48,
        height=48,
        bgcolor=tema.FOLHA_ESCURA,
        border_radius=ft.BorderRadius.all(999),
        alignment=ft.Alignment.CENTER,
    )

    resumo = componentes.cartao(
        ft.Row(
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                selo,
                ft.Column(
                    spacing=2,
                    tight=True,
                    controls=[
                        ft.Text(
                            "Ciclo de foco concluído",
                            size=16,
                            weight=ft.FontWeight.W_600,
                            color=tema.TEXTO,
                        ),
                        ft.Text(
                            f"{minutos} minutos sem interrupção",
                            size=13,
                            color=tema.TEXTO_SUAVE,
                        ),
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
            componentes.tomate(150, feliz=True),
            ft.Container(height=22),
            ft.Text("Tempo esgotado!", size=30, weight=ft.FontWeight.W_700, color=tema.TEXTO),
            ft.Container(height=6),
            ft.Text(
                "Levante, respire e beba água\nantes de voltar ao próximo ciclo.",
                size=14,
                color=tema.TEXTO_SUAVE,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=28),
            resumo,
            ft.Container(height=32),
            componentes.botao_principal(
                componentes.rotulo_botao("Novo ciclo"),
                on_click=on_novo_ciclo,
                icone=ft.Icons.REFRESH_ROUNDED,
                cor=tema.FOLHA_ESCURA,
            ),
        ],
    )
