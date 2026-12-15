import argparse
import json
import re
import urllib.parse
import urllib.error
import urllib.request

import ollama

from utils.SYSTEM_PROMPT import SYSTEM_PROMPT

MODEL = "qwen2.5:1.5b"


def get_weather(location: str) -> str:
    """Get the current weather for a location using wttr.in."""
    encoded_location = urllib.parse.quote(location)
    url = f"https://wttr.in/{encoded_location}?format=j1"

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "my-first-ai-agent"},
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.load(response)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
        raise RuntimeError(
            f"Could not retrieve weather for {location}: {error}"
        ) from error

    try:
        current = data["current_condition"][0]
        place = data["nearest_area"][0]
        area = place["areaName"][0]["value"]
        country = place["country"][0]["value"]
        description = current["weatherDesc"][0]["value"]
        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        humidity = current["humidity"]

        return (
            f"{area}, {country}: {description}, {temperature} C "
            f"(feels like {feels_like} C), humidity {humidity}%"
        )
    except (KeyError, IndexError, TypeError) as error:
        raise RuntimeError(
            "The weather service returned an unexpected response"
        ) from error


def parse_action(response: str) -> dict | None:
    """Extract a get_weather action from the model's JSON or fenced JSON output."""
    match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", response, re.DOTALL)
    if match:
        candidate = match.group(1)
    else:
        match = re.search(r"\{.*\}", response, re.DOTALL)
        candidate = match.group(0) if match else ""

    if not candidate:
        return None

    try:
        action = json.loads(candidate)
    except json.JSONDecodeError:
        return None

    if action.get("action") != "get_weather":
        return None
    return action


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


def main() -> None:
    parser = argparse.ArgumentParser(description="A small Ollama weather agent")
    parser.add_argument(
        "question",
        nargs="?",
        help="Question to ask (for example: What's the weather in London?)",
    )
    args = parser.parse_args()

    question = args.question
    if not question:
        try:
            question = input("Question: ").strip()
        except EOFError:
            question = ""

    if not question:
        parser.error("Please provide a question.")

    print(run_agent(question))


if __name__ == "__main__":
    main()
