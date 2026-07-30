import os
import sys

import requests
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()


def get_current_weather(city: str) -> str:
    """Get the current weather for a city from OpenWeatherMap.

    Args:
        city: The city name, e.g. "Lisbon" or "Rome".
    """
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={
            "q": city,
            "appid": os.environ["OPENWEATHER_API_KEY"],
            "units": "metric",
        },
    )
    if not response.ok:
        return f"Could not retrieve weather for {city}: {response.text}"

    data = response.json()
    description = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    return (
        f"Current weather in {city}: {description}, {temp}°C "
        f"(feels like {feels_like}°C), humidity {humidity}%."
    )


def get_city_coordinates(city: str) -> str:
    """Get the geographic coordinates of a city using OpenStreetMap.

    Args:
        city: The city name, e.g. "Lisbon" or "Rome".
    """
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": city, "format": "json", "limit": 1},
        headers={"User-Agent": "TripPlanningAgent/1.0"},
    )
    if not response.ok or not response.json():
        return f"Could not retrieve coordinates for {city}."

    result = response.json()[0]
    return (
        f"{city} ({result['display_name']}): "
        f"latitude {result['lat']}, longitude {result['lon']}."
    )


destination_researcher = Agent(
    name="Destination Researcher",
    role="Compares travel destinations using web search",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Destination Data Researcher Agent. "
        "You compare multiple travel destinations for a group trip, "
        "considering flights, weather, and general trends."
    ),
    tools=[SerperTools(), get_current_weather, get_city_coordinates],
    markdown=True,
)

if __name__ == "__main__":
    destination_researcher.print_response(
        "Compare Barcelona, Rome, and Lisbon for a 5-day group trip in September."
    )
