import pandas as pd
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("Groq_API_KEY")
)

lista_de_perguntas = [
    "Quem é o maior campeão da história da Uefa Champions League",
    "Qual jogador detém o recorde de maior número de gols marcados em toda a história da Champions League?",
    "Em que ano a competição deixou de se chamar 'Copa dos Clubes Campeões Europeus' e passou a ser oficialmente a 'UEFA Champions League'?",
    "Quem foi o autor do gol mais rápido da história da Champions, marcado em apenas 10,12 segundos?",
    "Quais são os únicos dois jogadores que conseguiram marcar 5 gols em uma única partida da Champions League?",
    "Qual estádio sediou o maior número de finais da Champions League até hoje?",
    "Quem é o jogador que mais vezes conquistou o título da Champions League (6 títulos)?",
    "Qual clube detém o recorde de ter perdido o maior número de finais na história da Champions?",
    "O hino da Champions League é cantado em quais idiomas?",
    "Qual foi o primeiro clube da Inglaterra a conquistar o título da UCL?"
]

with open('perguntas_ucl.txt', 'w', encoding='utf-8') as f:
    for pergunta in lista_de_perguntas :
        f.write(pergunta + '\n')

with open('perguntas_ucl.txt', 'r', encoding='utf-8') as f:
    perguntas = [linha.strip() for linha in f.readlines()]

respostas_llm = []
respostas_usuario = []

print("--- BEM-VINDO AO QUIZ DA CHAMPIONS LEAGUE ---")

for i, pergunta in enumerate (perguntas, 1):
    print(f"\nPergunta {i}: {pergunta}")

    resposta_user = input("Sua Resposta: ")
    respostas_usuario.append(resposta_user)

    print("Consultando o LLM...")

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "Responda de forma curta e objetiva"},
            {"role": "user", "content": pergunta}
        ],
        temperature=0.3
    )

    resposta_llm = completion.choices[0].message.content
    respostas_llm.append(resposta_llm)

    print(f"Resposta do LLM: {resposta_llm}\n")
    print("-" * 40)

print("\n--- FIM DO QUIZ ---")

dataframe = pd.DataFrame({
    "Pergunta": perguntas,
    "Resposta do Usuário": respostas_usuario,
    "Resposta do LLM": respostas_llm
})

dataframe.to_csv("resultados_quiz.csv", index=False, encoding="utf-8")
print("Resultados salvos em 'resultados_quiz.csv' \n")

print("Lendo arquivo CSV com Pandas: \n")
data_frame_lido = pd.read_csv("resultados_quiz.csv")
print(data_frame_lido)