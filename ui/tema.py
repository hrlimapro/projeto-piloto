"""Paleta pastel e medidas visuais do Pomodoro.

Além das cores soltas, este arquivo define um `EstiloDeEstado` para cada
fase do timer ("Foco", "Pausa Curta" e "Pausa Longa"). As chaves de
`ESTILOS` são exatamente os valores de `PomodoroTimer.estado_atual`, então
a tela sabe se pintar sozinha a partir do estado da lógica.
"""

from dataclasses import dataclass

# --- Fundos --------------------------------------------------------------
FUNDO_FOCO = "#FFF6F2"          # creme rosado
FUNDO_PAUSA_CURTA = "#F1F8F3"   # menta bem claro
FUNDO_PAUSA_LONGA = "#F5F2FB"   # lavanda bem claro
CARTAO = "#FFFFFF"
BRANCO = "#FFFFFF"

# --- Tomate --------------------------------------------------------------
TOMATE_CLARO = "#FFC9C1"
TOMATE = "#F5A8A0"
TOMATE_ESCURO = "#E68C84"

# --- Folhas / acentos ----------------------------------------------------
FOLHA = "#A8D8BC"
FOLHA_ESCURA = "#7FBF9A"
FOLHA_CLARA = "#C7E8D5"
AREIA = "#FBE3CE"
LAVANDA = "#B3A4DE"
LAVANDA_CLARA = "#E2DAF5"
BLUSH = "#F6B4C2"

# --- Texto ---------------------------------------------------------------
TEXTO = "#5E4B4B"
TEXTO_SUAVE = "#A38F8F"
ROSTO = "#7A5B57"               # traços do rostinho do tomate

# --- Medidas -------------------------------------------------------------
RAIO_CARTAO = 32
LARGURA_JANELA = 420
ALTURA_JANELA = 760


@dataclass(frozen=True)
class EstiloDeEstado:
    """Como o app se pinta e se apresenta em cada fase do ciclo."""

    rotulo: str          # texto da etiqueta (ex.: "Pausa curta")
    fundo: str           # cor de fundo da página
    acento: str          # botão principal, selo e destaques
    acento_claro: str    # mesmo acento em tom mais leve (botão desabilitado)
    etiqueta: str        # fundo da pílula de estado
    expressao: str       # expressão do tomate nessa fase
    convite: str         # frase exibida abaixo do relógio quando parado
    incentivo: str       # frase exibida enquanto o tempo corre


ESTILOS = {
    "Foco": EstiloDeEstado(
        rotulo="Foco",
        fundo=FUNDO_FOCO,
        acento=TOMATE,
        acento_claro=TOMATE_CLARO,
        etiqueta=AREIA,
        expressao="neutro",
        convite="Pronto para começar?",
        incentivo="Mantenha o foco até o fim do ciclo.",
    ),
    "Pausa Curta": EstiloDeEstado(
        rotulo="Pausa curta",
        fundo=FUNDO_PAUSA_CURTA,
        acento=FOLHA_ESCURA,
        acento_claro=FOLHA_CLARA,
        etiqueta=FOLHA_CLARA,
        expressao="descansando",
        convite="Cinco minutos só para você.",
        incentivo="Descanse de verdade: saia da tela.",
    ),
    "Pausa Longa": EstiloDeEstado(
        rotulo="Pausa longa",
        fundo=FUNDO_PAUSA_LONGA,
        acento=LAVANDA,
        acento_claro=LAVANDA_CLARA,
        etiqueta=LAVANDA_CLARA,
        expressao="descansando",
        convite="Você fechou quatro ciclos. Respire.",
        incentivo="Quinze minutos: aproveite sem culpa.",
    ),
}


def estilo_de(estado: str) -> EstiloDeEstado:
    """Devolve o estilo do estado atual (com o Foco como padrão seguro)."""
    return ESTILOS.get(estado, ESTILOS["Foco"])
