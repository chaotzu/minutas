from ollama import chat

MODEL = "qwen2.5:14b"  # o llama3.1:8b


def ask_llm(prompt: str) -> str:
    response = chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.message.content