import ollama

output = ollama.chat(
    model="qwen2:7b",
    messages=[{"role": "user", "content": "The capital of Ethiopia is"}]
)
print(output.message.content)