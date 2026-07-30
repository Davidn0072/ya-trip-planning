import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

destination_researcher = Agent(
    name="Destination Researcher",
    role="Compares travel destinations using web search",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Destination Data Researcher Agent. "
        "You compare multiple travel destinations for a group trip, "
        "considering flights, weather, and general trends."
    ),
    tools=[SerperTools()],
    markdown=True,
)

if __name__ == "__main__":
    destination_researcher.print_response(
        "Compare Barcelona, Rome, and Lisbon for a 5-day group trip in September."
    )
