from smolagents import tools

import json
import urllib.parse
import urllib.error
import urllib.request


@tools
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
