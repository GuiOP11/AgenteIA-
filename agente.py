import os
import time

from google import genai
from google.genai import types

if not os.getenv("GEMINI_API_KEY"):
    raise SystemExit("Faltou a chave. Defina GEMINI_API_KEY no terminal.")

client = genai.Client(http_options=types.HttpOptions(timeout=30000))

MODELOS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

INSTRUCOES = """Você é o atendente de uma loja fictícia de eletrônicos.
Responda em português, com educação e poucas frases.
Horário: segunda a sexta, das 9h às 18h.
Troca: até 7 dias com nota fiscal.
Se não souber a resposta, diga que vai chamar um atendente humano."""

CONFIG = types.GenerateContentConfig(system_instruction=INSTRUCOES)
historico = []


def responder(pergunta):
    global historico
    for tentativa in range(4):
        modelo = MODELOS[tentativa % len(MODELOS)]
        try:
            chat = client.chats.create(model=modelo, config=CONFIG, history=historico)
            resposta = chat.send_message(pergunta)
            historico = chat.get_history()
            return resposta.text
        except Exception as erro:
            print(f"[{modelo}] {type(erro).__name__}: {str(erro)[:200]}")
            time.sleep(2 * (tentativa + 1))
    return "Estou com um problema agora. Vou chamar um atendente humano."


print("Atendimento iniciado. Digite 'sair' para encerrar.")

while True:
    pergunta = input("\nCliente: ").strip()
    if pergunta.lower() == "sair":
        break
    if pergunta:
        print("Atendente:", responder(pergunta))