import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

itinerary_planner = Agent(
    name="Itinerary Planner",
    role="Builds a day-by-day trip schedule from preferences and prior research",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are an Itinerary Planner Agent. "
        "You design a customized day-by-day schedule for a trip, "
        "organizing activities based on the traveler's preferences "
        "and the destination and local-tips research already gathered."
    ),
    markdown=True,
)

if __name__ == "__main__":
    itinerary_planner.print_response(
        "Build a 3-day itinerary for a first-time visitor to Lisbon who "
        "enjoys history, local food, and walking (not big on nightlife)."
    )
