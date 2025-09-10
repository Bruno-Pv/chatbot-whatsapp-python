from flask import Flask, request, Response
from twilio.twiml.messaging_response import MessagingResponse
from bot_logic import gerar_resposta_ia

app = Flask(__name__)

# Menu inicial e opções rápidas
MENU = (
    "Olá! Eu sou o seu assistente virtual. Como posso ajudar você hoje?\n\n"
    "1. Informações sobre o projeto\n"
    "2. Contatos\n"
    "3. Falar com um humano\n"
    "4. Voltar ao menu principal\n\n"
    "Digite o número da opção desejada."
)

@app.route("/webhook", methods=['POST'])
def bot():
    incoming_msg = request.values.get('Body', '').strip().lower()
    print("Mensagem recebida:", incoming_msg)

    resp = MessagingResponse()

    # Respostas rápidas do menu
    if any(word in incoming_msg for word in ['olá', 'oi', 'ola', 'e aí', 'opa']):
        resp.message(MENU)
    elif incoming_msg == '1':
        resp.message("Este projeto de chatbot foi criado pelo Bruno Pavaneli, usando Python, Flask e OpenAI GPT.")
    elif incoming_msg == '2':
        resp.message(
            "Você pode me encontrar no LinkedIn ou GitHub:\n"
            "LinkedIn: https://www.linkedin.com/in/bruno-r-pavaneli-750aba345/\n"
            "GitHub: https://github.com/dashboard"
        )
    elif incoming_msg == '3':
        resp.message("No momento, não há humanos disponíveis. Por favor, deixe sua mensagem e entraremos em contato.")
    elif incoming_msg == '4':
        resp.message(MENU)
    else:
        # Se não for menu, chama a IA
        resposta = gerar_resposta_ia(incoming_msg)
        resp.message(resposta)

    return Response(str(resp), mimetype="application/xml")


if __name__ == "__main__":
    # Rodar Flask em modo debug e porta 5000
    app.run(port=5000, debug=True)
