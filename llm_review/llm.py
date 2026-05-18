from groq import Groq
import time
import pandas as pd

with open('key.txt', 'r') as key:
    key_groq = key.read().strip()

client = Groq(api_key=key_groq)

classificacoes = []

df_reviews = pd.read_csv('reviews.csv')
colunas_reviews = df_reviews['reviewText']

def processar_reviews():
    for i, review in enumerate(df_reviews['reviewText']):
        try:
            prompt = f'Classifique o seguinte feedback palavra: Positivo, Negativo ou Neutro, nada mais do que uma única palavra.\n\nFeedback: {review}'

            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0,
                max_completion_tokens=8192,
                top_p=1,
            )

            sentimento = completion.choices[0].message.content.strip()
            classificacoes.append(sentimento)
            print(f"Review {i+1}: {sentimento}")

            time.sleep(20)  # Aguardar 15 segundos para evitar atingir o limite de taxa
        except Exception as e:
            print(f"Erro no item {i}: {e}")
            classificacoes.append('Erro')

    print('\nProcessamento concluído!')



processar_reviews()