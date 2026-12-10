import json

#CARREGA O HISTÓRICO DO .JSON
def carregar_historico():
    try:
        with open("historico.json", "r", encoding="utf-8") as file:
            return json.load(file)
        
    # CASO O ARQUIVO NÃO EXISTA, ESTEJA VAZIO OU TENHA UM JSON INVÁLIDO
    # ELE RETORNA UMA LISTA VAZIA ([]) PARA NÃO QUEBRAR O CÓDIGO!
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        return []
    
#ARMAZENA O HISTORICO EM UMA VARIÁVEL    
h=carregar_historico()

#USANDO O APPEND, ADICIONA NOVOS DIALOGOS NO HISTÓRICO
def guardar_historico(role, content):
    h.append({"role": role, "content": content})
    salvar_historico()

#SALVA TUDO DA VARIAVEL NO .JSON, CRIANDO ASSIM UM HISTÓRICO
def salvar_historico():
    with open ("historico.json", "w", encoding="utf-8") as arquivo:
        json.dump(h, arquivo, indent= 4, ensure_ascii=False)

