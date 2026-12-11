import ollama
from SYSTEM_PROMPT import SYSTEM_PROMPT

output = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Why would someone become so fat?"},
    ],
    stream=False,
    max_tokens=200,
    extra_body={"thinking": {"type": "disabled"}},
)
print(output.message.content)
