from google import genai
from google.genai import types

client = genai.Client()

INSTRUCOES = """Você é o atendente de uma loja fictícia de eletrônicos.
Responda em português, com educação e poucas frases.
Horário: segunda a sexta, das 9h às 18h.
Troca: até 7 dias com nota fiscal.
Se não souber a resposta, diga que vai chamar um atendente humano."""

chat = client.chats.create(
    model="gemini-3.8-flash",
    config=types.GenerateContentConfig(system_instruction=INSTRUCOES),
)

print("Atendimento iniciado. Digite 'sair' para encerrar.")

while True:
    pergunta = input("\nCliente: ").strip()
    if pergunta.lower() == "sair":
        break
    if pergunta:
        print("Atendente:", chat.send_message(pergunta).text)