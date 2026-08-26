"""Componentes visuais reutilizáveis das telas.

O destaque é a função `tomate()`: o ícone principal do app é desenhado com
controles do próprio Flet (containers arredondados dentro de um Stack),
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


def _arco(
    largura: float,
    altura: float,
    espessura: float,
    esquerda: float,
    topo: float,
    para_cima: bool,
) -> ft.Container:
    """Meia-elipse traçada só com borda: vira sorriso ou olho fechado."""
    lado = ft.BorderSide(espessura, tema.ROSTO)
    if para_cima:  # olho feliz, arco virado para cima
        borda = ft.Border.only(top=lado)
        raio = ft.BorderRadius(top_left=largura, top_right=largura, bottom_left=0, bottom_right=0)
    else:  # sorriso
        borda = ft.Border.only(bottom=lado)
        raio = ft.BorderRadius(top_left=0, top_right=0, bottom_left=largura, bottom_right=largura)

    return ft.Container(
        width=largura,
        height=altura,
        left=esquerda,
        top=topo,
        border=borda,
        border_radius=raio,
    )


def _olhos(expressao: str, tamanho: float, centro_x: float, topo: float) -> list[ft.Control]:
    """Monta o par de olhos de acordo com a expressão pedida."""
    if expressao == "feliz":  # olhos fechados de contentamento
        largura, altura = tamanho * 0.11, tamanho * 0.06
        espessura = tamanho * 0.022
        return [
            _arco(largura, altura, espessura, centro_x - tamanho * 0.21, topo, True),
            _arco(largura, altura, espessura, centro_x + tamanho * 0.10, topo, True),
        ]

    if expressao == "descansando":  # olhos fechados, relaxados
        largura, altura = tamanho * 0.11, tamanho * 0.022
        return [
            _oval(largura, altura, tema.ROSTO, centro_x - tamanho * 0.21, topo + altura),
            _oval(largura, altura, tema.ROSTO, centro_x + tamanho * 0.10, topo + altura),
        ]

    olho = tamanho * 0.058  # "neutro": olhos abertos
    return [
        _oval(olho, olho, tema.ROSTO, centro_x - tamanho * 0.16, topo),
        _oval(olho, olho, tema.ROSTO, centro_x + tamanho * 0.10, topo),
    ]


def tomate(tamanho: float = 150, expressao: str = "neutro") -> ft.Control:
    """Desenha o tomate, ícone principal do app.

    Args:
        tamanho: largura do tomate em pixels (o resto é proporcional).
        expressao: "neutro" (foco), "feliz" (fim de ciclo) ou
            "descansando" (pausas).
    """
    largura = tamanho
    altura = tamanho * 0.88
    topo_corpo = tamanho * 0.20          # espaço reservado para folhas e cabinho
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
        bgcolor=tema.FOLHA_ESCURA,  # tom mais fechado: dá profundidade
        border_radius=ft.BorderRadius(
            top_left=folha_altura * 0.35,
            top_right=ponta,
            bottom_left=ponta,
            bottom_right=folha_altura * 0.35,
        ),
        rotate=ft.Rotate(0.38),
    )

    # --- Rostinho ---------------------------------------------------------
    olhos_topo = topo_corpo + altura * 0.34
    olhos = _olhos(expressao, tamanho, centro_x, olhos_topo)

    blush = ft.Colors.with_opacity(0.55, tema.BLUSH)
    bochechas = [
        _oval(
            tamanho * 0.15, tamanho * 0.09, blush,
            centro_x - tamanho * 0.34, olhos_topo + tamanho * 0.06,
        ),
        _oval(
            tamanho * 0.15, tamanho * 0.09, blush,
            centro_x + tamanho * 0.19, olhos_topo + tamanho * 0.06,
        ),
    ]

    feliz = expressao == "feliz"
    sorriso_largura = tamanho * (0.26 if feliz else 0.19)
    sorriso_altura = tamanho * (0.15 if feliz else 0.09)
    sorriso = _arco(
        sorriso_largura,
        sorriso_altura,
        tamanho * 0.028,
        centro_x - sorriso_largura / 2,
        olhos_topo + tamanho * 0.09,
        para_cima=False,
    )

    return ft.Stack(
        width=largura,
        height=topo_corpo + altura,
        controls=[
            cabinho,
            corpo,
            brilho,
            *bochechas,
            *olhos,
            sorriso,
            folha_esquerda,
            folha_direita,
        ],
    )


def etiqueta(texto: str, cor_fundo: str) -> ft.Container:
    """Pílula pequena que identifica o ciclo atual (ex.: FOCO)."""
    return ft.Container(
        content=ft.Text(
            texto.upper(),
            size=12,
            weight=ft.FontWeight.W_700,
            color=tema.TEXTO,
            style=ft.TextStyle(letter_spacing=1.6),
        ),
        bgcolor=cor_fundo,
        padding=ft.Padding(left=16, top=7, right=16, bottom=7),
        border_radius=ft.BorderRadius.all(999),
    )


def cartao(conteudo: ft.Control, largura: float = 300) -> ft.Container:
    """Cartão branco arredondado com sombra suave."""
    return ft.Container(
        content=conteudo,
        width=largura,
        bgcolor=tema.CARTAO,
        padding=ft.Padding(left=28, top=24, right=28, bottom=24),
        border_radius=ft.BorderRadius.all(tema.RAIO_CARTAO),
        shadow=ft.BoxShadow(
            blur_radius=34,
            color=ft.Colors.with_opacity(0.13, tema.TEXTO),
            offset=ft.Offset(0, 14),
        ),
    )


def rotulo_botao(texto: str) -> ft.Text:
    """Texto padrão usado dentro do botão principal."""
    return ft.Text(texto, size=18, weight=ft.FontWeight.W_600, color=tema.BRANCO)


def botao_principal(
    rotulo: ft.Text,
    on_click,
    icone: ft.Icon | None = None,
    cor: str = tema.TOMATE,
    cor_desabilitada: str = tema.TOMATE_CLARO,
) -> ft.FilledButton:
    """Botão pílula de ação principal.

    Recebe o `ft.Text` do rótulo (e opcionalmente o `ft.Icon`) em vez de
    strings, para que a tela troque texto e ícone depois sem reconstruir o
    botão inteiro.
    """
    conteudo = [rotulo] if icone is None else [icone, rotulo]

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
                ft.ControlState.DISABLED: cor_desabilitada,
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


def botao_secundario(
    texto: str,
    on_click,
    icone: str | None = None,
    cor: str = tema.TOMATE,
) -> ft.OutlinedButton:
    """Botão vazado, para ações de apoio (ex.: Reiniciar)."""
    conteudo = [ft.Text(texto, size=15, weight=ft.FontWeight.W_600, color=cor)]
    if icone:
        conteudo.insert(0, ft.Icon(icone, size=18, color=cor))

    return ft.OutlinedButton(
        content=ft.Row(
            controls=conteudo, spacing=8, tight=True, alignment=ft.MainAxisAlignment.CENTER
        ),
        width=260,
        height=48,
        on_click=on_click,
        style=ft.ButtonStyle(
            color=cor,
            side=ft.BorderSide(1.4, ft.Colors.with_opacity(0.55, cor)),
            shape=ft.StadiumBorder(),
            overlay_color=ft.Colors.with_opacity(0.08, cor),
        ),
    )


def link(texto: str, on_click, icone: str | None = None) -> ft.TextButton:
    """Ação discreta em forma de link (ex.: Ver histórico)."""
    conteudo = [ft.Text(texto, size=14, color=tema.TEXTO_SUAVE)]
    if icone:
        conteudo.insert(0, ft.Icon(icone, size=16, color=tema.TEXTO_SUAVE))

    return ft.TextButton(
        content=ft.Row(
            controls=conteudo, spacing=6, tight=True, alignment=ft.MainAxisAlignment.CENTER
        ),
        on_click=on_click,
        style=ft.ButtonStyle(
            overlay_color=ft.Colors.with_opacity(0.06, tema.TEXTO),
            shape=ft.StadiumBorder(),
        ),
    )
