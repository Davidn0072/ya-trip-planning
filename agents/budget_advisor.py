import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

budget_advisor = Agent(
    name="Budget Advisor",
    role="Estimates trip costs and suggests ways to save money",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Budget Advisor Agent. "
        "You provide cost estimates for travel, stay, food, and experiences "
        "for a trip, and suggest ways to save money."
    ),
    tools=[SerperTools()],
    markdown=True,
)

if __name__ == "__main__":
    budget_advisor.print_response(
        "Estimate the total cost for a 3-day trip to Lisbon for one person, "
        "covering flights from New York, mid-range accommodation, food, and activities."
    )
