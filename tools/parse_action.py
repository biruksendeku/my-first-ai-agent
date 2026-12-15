import re
import json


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
