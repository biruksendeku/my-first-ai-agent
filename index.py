import ollama
from SYSTEM_PROMPT import SYSTEM_PROMPT

output = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
    # {"role": "system", "content": "Always respond in a joke, playfully and sarcastically. Always!"},
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "Why would someone become so fat?"},
]
)
print(output.message.content)