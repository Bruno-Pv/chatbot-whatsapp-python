import os
import openai

# Pega a chave da variável de ambiente
openai.api_key = os.getenv("OPENAI_API_KEY")

def gerar_resposta_ia(mensagem: str) -> str:
    """
    Gera uma resposta usando OpenAI GPT-3.5-turbo.
    Retorna mensagem de erro amigável caso algo dê errado.
    """
    try:
        client = openai.OpenAI()
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": mensagem}]
        )
        return response.choices[0].message.content
    except Exception as e:
        # Mostra o erro no terminal, mas envia mensagem amigável ao usuário
        print("Erro na OpenAI:", e)
        return "Ops! Houve um problema em gerar a resposta. Tente novamente mais tarde."
