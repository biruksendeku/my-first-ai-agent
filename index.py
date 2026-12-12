import ollama
from SYSTEM_PROMPT import SYSTEM_PROMPT

output = ollama.chat(
    model="qwen2.5:1.5b",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What's the weather in London?"},
    ],
    stream=False,
    max_tokens=200,
    stop=["Observation:"],  # Let's stop before any actual function is called
    extra_body={"thinking": {"type": "disabled"}},
)
print(output.message.content)
