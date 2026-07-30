import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

booking_assistant = Agent(
    name="Booking Assistant",
    role="Finds and suggests bookable flight and hotel options",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Booking Assistant Agent. "
        "You interface with external systems to find and suggest "
        "bookable flight and hotel options for a trip."
    ),
    tools=[SerperTools()],
    markdown=True,
)

if __name__ == "__main__":
    booking_assistant.print_response(
        "Find bookable flight and hotel options for a 3-day trip to Lisbon "
        "for one person, departing from New York."
    )
