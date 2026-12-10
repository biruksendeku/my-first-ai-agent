import ollama

output = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[{
        "role": "user", "content": "Why would someone become so fat?"
    }]
)
print(output.message.content)