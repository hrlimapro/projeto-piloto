import json
import os
from datetime import datetime

# Caminho absoluto (ao lado deste arquivo) para o log funcionar mesmo
# quando o app e iniciado de outra pasta.
PASTA_DADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CAMINHO_ARQUIVO = os.path.join(PASTA_DADOS, "log.json")

def ler_historico():
    """Lê o arquivo JSON e retorna a lista de ciclos. Se não existir, retorna lista vazia."""
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
        
    try:
        with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except json.JSONDecodeError:
        return []

def salvar_ciclo_concluido(tipo_ciclo="Foco"):
    """Adiciona um novo ciclo concluído ao arquivo JSON."""
    if not os.path.exists(PASTA_DADOS):
        os.makedirs(PASTA_DADOS)
        
    historico = ler_historico()
    
    # Pega a data/hora atual
    agora = datetime.now()
    data_hoje = agora.strftime("%d/%m/%Y")
    data_hora_completa = agora.strftime("%d/%m/%Y %H:%M:%S")
    
    # Filtra o histórico para contar quantos ciclos de 'Foco' já tem hoje
    # Ele compara se os 10 primeiros caracteres do 'data_hora' batem com a data de hoje
    ciclos_hoje = sum(1 for ciclo in historico if ciclo.get("tipo") == "Foco" and ciclo.get("data_hora", "").startswith(data_hoje))
    
    novo_registro = {
        "tipo": tipo_ciclo,
        "data_hora": data_hora_completa,
        "ciclo_do_dia": ciclos_hoje + 1  # Adiciona o número daquele ciclo no dia
    }
    
    historico.append(novo_registro)
    
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(historico, arquivo, indent=4, ensure_ascii=False)