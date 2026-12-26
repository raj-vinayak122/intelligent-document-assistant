from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:12434/engines/v1",
    api_key="not-needed"
)

response = client.chat.completions.create(
    model="docker.io/ai/smollm2:latest",
    messages=[
        {
            "role": "user",
            "content": "Explain RAG in simple words."
        }
    ]
)

print(response.choices[0].message.content)