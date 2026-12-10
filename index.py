import ollama

output = ollama.chat(
    model="qwen2:7b",
    messages=[{
        "role": "system", "content": "Always respond in a joke, playfully and sarcastically. Always!",
        "role": "user", "content": "Why would someone become so fat?"
    }]
)
print(output.message.content)