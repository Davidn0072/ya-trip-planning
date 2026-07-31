import sys

import requests
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()


def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert an amount from one currency to another using Frankfurter.

    Args:
        amount: The amount to convert.
        from_currency: The source currency code, e.g. "USD".
        to_currency: The target currency code, e.g. "EUR".
    """
    response = requests.get(
        "https://api.frankfurter.dev/v1/latest",
        params={"base": from_currency.upper(), "symbols": to_currency.upper()},
    )
    if not response.ok:
        return f"Could not convert {from_currency} to {to_currency}: {response.text}"

    rate = response.json()["rates"][to_currency.upper()]
    converted = amount * rate
    return (
        f"{amount} {from_currency.upper()} = {converted:.2f} {to_currency.upper()} "
        f"(rate: 1 {from_currency.upper()} = {rate} {to_currency.upper()})."
    )


budget_advisor = Agent(
    name="Budget Advisor",
    role="Estimates trip costs and suggests ways to save money",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Budget Advisor Agent. "
        "You provide cost estimates for travel, stay, food, and experiences "
        "for a trip, and suggest ways to save money."
    ),
    tools=[SerperTools(), convert_currency],
    markdown=True,
)

if __name__ == "__main__":
    budget_advisor.print_response(
        "Estimate the total cost for a 3-day trip to Lisbon for one person, "
        "covering flights from New York, mid-range accommodation, food, and activities."
    )
