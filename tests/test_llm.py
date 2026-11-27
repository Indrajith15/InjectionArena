import ollama

response = ollama.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Explain Agentic AI in simple terms."
        }
    ]
)

print(response["message"]["content"])   