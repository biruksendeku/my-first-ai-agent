import ollama
from smolagents import tools

from utils.SYSTEM_PROMPT import SYSTEM_PROMPT
from tools.parse_action import parse_action
from tools.get_weather import get_weather

MODEL = "qwen2.5:1.5b"


@tools
def run_agent(question: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for _ in range(3):
        output = ollama.chat(
            model=MODEL,
            messages=messages,
            stream=False,
            options={"num_predict": 250},
            extra_body={"thinking": {"type": "disabled"}},
        )
        content = output.message.content
        action = parse_action(content)

        if action is not None:
            action_input = action.get("action_input", {})
            location = action_input.get("location")
            if not isinstance(location, str) or not location.strip():
                observation = "The weather tool requires a non-empty location."
            else:
                try:
                    observation = get_weather(location.strip())
                except RuntimeError as error:
                    observation = str(error)

            messages.append({"role": "assistant", "content": content})
            messages.append(
                {
                    "role": "user",
                    "content": f"Observation: {observation}\n"
                    "Continue using the required format and provide Final Answer:",
                }
            )
            continue

        if "Final Answer:" in content:
            return content.split("Final Answer:", 1)[1].strip()
        return content

    return "I could not complete the weather request after 3 attempts."
