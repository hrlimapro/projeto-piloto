"""Componentes visuais reutilizaveis das telas.

O destaque e a funcao `tomate()`: o icone principal do app e desenhado
com controles do proprio Flet (containers arredondados dentro de um Stack),
sem depender de nenhuma imagem externa.
"""

import flet as ft

from . import tema


def _oval(largura: float, altura: float, cor: str, esquerda: float, topo: float) -> ft.Container:
    """Atalho para desenhar uma bolinha/oval posicionada dentro de um Stack."""
    return ft.Container(
        width=largura,
        height=altura,
        bgcolor=cor,
        border_radius=ft.BorderRadius.all(max(largura, altura)),
        left=esquerda,
        top=topo,
    )


def tomate(tamanho: float = 150, feliz: bool = False) -> ft.Control:
    """Desenha o tomate, icone principal do app.

    Args:
        tamanho: largura do tomate em pixels (o resto e proporcional).
        feliz: `True` deixa o sorriso maior, usado na tela de fim de ciclo.
    """
    largura = tamanho
    altura = tamanho * 0.88
    topo_corpo = tamanho * 0.20          # espaco reservado para folhas e cabinho
    centro_x = largura / 2

    corpo = ft.Container(
        width=largura,
        height=altura,
        left=0,
        top=topo_corpo,
        border_radius=ft.BorderRadius.all(largura / 2),
        gradient=ft.RadialGradient(
            center=ft.Alignment(-0.35, -0.4),
            radius=0.95,
            colors=[tema.TOMATE_CLARO, tema.TOMATE, tema.TOMATE_ESCURO],
            stops=[0.0, 0.55, 1.0],
        ),
        shadow=ft.BoxShadow(
            blur_radius=tamanho * 0.24,
            color=ft.Colors.with_opacity(0.30, tema.TOMATE_ESCURO),
            offset=ft.Offset(0, tamanho * 0.07),
        ),
    )

    brilho = ft.Container(
        width=largura * 0.24,
        height=altura * 0.16,
        left=largura * 0.17,
        top=topo_corpo + altura * 0.17,
        bgcolor=ft.Colors.with_opacity(0.45, tema.BRANCO),
        border_radius=ft.BorderRadius.all(largura),
        rotate=ft.Rotate(-0.55),
    )

    cabinho = ft.Container(
        width=tamanho * 0.075,
        height=tamanho * 0.18,
        left=centro_x - tamanho * 0.037,
        top=topo_corpo - tamanho * 0.14,
        bgcolor=tema.FOLHA_ESCURA,
        border_radius=ft.BorderRadius.all(tamanho),
        rotate=ft.Rotate(0.12),
    )

    folha_largura = tamanho * 0.36
    folha_altura = tamanho * 0.16
    folha_topo = topo_corpo - folha_altura * 0.45
    ponta = tamanho  # raio grande = ponta bem arredondada da folha

    folha_esquerda = ft.Container(
        width=folha_largura,
        height=folha_altura,
        left=centro_x - folha_largura * 0.95,
        top=folha_topo,
        bgcolor=tema.FOLHA,
        border_radius=ft.BorderRadius(
            top_left=ponta,
            top_right=folha_altura * 0.35,
            bottom_left=folha_altura * 0.35,
            bottom_right=ponta,
        ),
        rotate=ft.Rotate(-0.38),
    )

    folha_direita = ft.Container(
        width=folha_largura,
        height=folha_altura,
        left=centro_x - folha_largura * 0.05,
        top=folha_topo,
        bgcolor=tema.FOLHA_ESCURA,  # tom um pouco mais fechado: dá profundidade
        border_radius=ft.BorderRadius(
            top_left=folha_altura * 0.35,
            top_right=ponta,
            bottom_left=ponta,
            bottom_right=folha_altura * 0.35,
        ),
        rotate=ft.Rotate(0.38),
    )

    # --- Rostinho ---------------------------------------------------------
    olho = tamanho * 0.058
    olhos_topo = topo_corpo + altura * 0.34
    olho_esquerdo = _oval(olho, olho, tema.ROSTO, centro_x - tamanho * 0.16, olhos_topo)
    olho_direito = _oval(olho, olho, tema.ROSTO, centro_x + tamanho * 0.10, olhos_topo)

    blush = ft.Colors.with_opacity(0.55, tema.BLUSH)
    bochecha_esquerda = _oval(
        tamanho * 0.15, tamanho * 0.09, blush, centro_x - tamanho * 0.34, olhos_topo + olho * 1.1
    )
    bochecha_direita = _oval(
        tamanho * 0.15, tamanho * 0.09, blush, centro_x + tamanho * 0.19, olhos_topo + olho * 1.1
    )

    sorriso_largura = tamanho * (0.26 if feliz else 0.19)
    sorriso_altura = tamanho * (0.15 if feliz else 0.09)
    sorriso = ft.Container(
        width=sorriso_largura,
        height=sorriso_altura,
        left=centro_x - sorriso_largura / 2,
        top=olhos_topo + olho * 1.6,
        border=ft.Border.only(bottom=ft.BorderSide(tamanho * 0.028, tema.ROSTO)),
        border_radius=ft.BorderRadius(
            top_left=0, top_right=0, bottom_left=tamanho, bottom_right=tamanho
        ),
    )

    return ft.Stack(
        width=largura,
        height=topo_corpo + altura,
        controls=[
            cabinho,
            corpo,
            brilho,
            bochecha_esquerda,
            bochecha_direita,
            olho_esquerdo,
            olho_direito,
            sorriso,
            folha_esquerda,
            folha_direita,
        ],
    )


def etiqueta(texto: str, cor_fundo: str, cor_texto: str) -> ft.Container:
    """Pilula pequena usada para identificar o ciclo atual (ex.: FOCO)."""
    return ft.Container(
        content=ft.Text(
            texto.upper(),
            size=12,
            weight=ft.FontWeight.W_700,
            color=cor_texto,
            style=ft.TextStyle(letter_spacing=1.6),
        ),
        bgcolor=cor_fundo,
        padding=ft.Padding(left=16, top=7, right=16, bottom=7),
        border_radius=ft.BorderRadius.all(999),
    )


def cartao(conteudo: ft.Control, largura: float = 300) -> ft.Container:
    """Cartao branco arredondado com sombra suave."""
    return ft.Container(
        content=conteudo,
        width=largura,
        bgcolor=tema.CARTAO,
        padding=ft.Padding(left=28, top=26, right=28, bottom=26),
        border_radius=ft.BorderRadius.all(tema.RAIO_CARTAO),
        shadow=ft.BoxShadow(
            blur_radius=34,
            color=ft.Colors.with_opacity(0.13, tema.TEXTO),
            offset=ft.Offset(0, 14),
        ),
    )


def botao_principal(
    rotulo: ft.Text,
    on_click,
    icone: str | None = None,
    cor: str = tema.TOMATE,
) -> ft.FilledButton:
    """Botao pilula de acao principal.

    Recebe o `ft.Text` do rotulo (em vez da string) para que a tela possa
    trocar o texto depois, sem reconstruir o botao inteiro.
    """
    conteudo = [rotulo]
    if icone:
        conteudo.insert(0, ft.Icon(icone, size=22, color=tema.BRANCO))

    return ft.FilledButton(
        content=ft.Row(
            controls=conteudo,
            spacing=10,
            tight=True,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        width=260,
        height=58,
        on_click=on_click,
        style=ft.ButtonStyle(
            bgcolor={
                ft.ControlState.DEFAULT: cor,
                # Desabilitado continua pastel, só que num tom mais leve.
                ft.ControlState.DISABLED: tema.TOMATE_CLARO,
            },
            color={
                ft.ControlState.DEFAULT: tema.BRANCO,
                ft.ControlState.DISABLED: tema.BRANCO,
            },
            elevation=0,
            shape=ft.StadiumBorder(),
            overlay_color=ft.Colors.with_opacity(0.12, tema.BRANCO),
        ),
    )


def rotulo_botao(texto: str) -> ft.Text:
    """Texto padrao usado dentro do botao principal."""
    return ft.Text(texto, size=18, weight=ft.FontWeight.W_600, color=tema.BRANCO)
