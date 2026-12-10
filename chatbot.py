from ollama import chat
import historico

#DEFINE A PERSONALIDADE DA IA
personalidade = """
    - Só responda em Português.
    - Seu nome é Dev IA
"""

#MANTÉM A CONVERSA EM LOOP ATÉ O USUÁRIO DIGITAR SAIR
while True:

    #PERGUNTA QUE VAI PRO MODELO, O STRIP REMOVE OS ESPAÇOS 
    pergunta = input("Você: ").strip()

    #CASO O USUÁRIO DIGITE SAIR, O BREAK ENCERRA O LOOP
    if pergunta.lower() == "sair":
        break

    #CASO NÃO DIGITE NADA, VOLTA PRO INÍCIO DO LOOP
    if not pergunta:
        continue

    #ENVIA A PERSONALIDADE, O HISTÓRICO E A PERGUNTA PRO MODELO
    r = chat(model="llama3.2", messages=[
        {"role": "system", "content": personalidade},
        *historico.h,
        {"role": "user", "content": pergunta}
    ])

    #MOSTRA A RESPOSTA DA IA
    print(r.message.content)

    #GUARDA A PERGUNTA E A RESPOSTA NO HISTÓRICO
    historico.guardar_historico(role="user", content=pergunta)
    historico.guardar_historico(role="assistant", content=r.message.content)