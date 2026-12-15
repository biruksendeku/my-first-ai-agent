"""When to use smolagents' @tool decorator, and when not to."""

import json

from smolagents import CodeAgent, tool


def parse_action(response: str) -> dict | None:
    """A regular helper: it parses text and is called directly by Python."""
    try:
        action = json.loads(response)
    except json.JSONDecodeError:
        return None

    return action if action.get("action") == "get_weather" else None


def get_weather_manually(location: str) -> str:
    """A regular function for a manually dispatched action."""
    return f"Call your weather API for {location!r} here."


def run_manually(model_response: str) -> str:
    """No @tool: this code itself decides when to call the helper."""
    action = parse_action(model_response)
    if action is None:
        return "No weather action found."

    location = action["action_input"]["location"]
    return get_weather_manually(location)


@tool
def get_weather_for_agent(location: str) -> str:
    """Get the current weather for a location."""
    return f"Call your weather API for {location!r} here."


def run_with_smolagents(question: str, model) -> str:
    """No @tool here: register the decorated function with the agent."""
    agent = CodeAgent(tools=[get_weather_for_agent], model=model)
    return agent.run(question)
