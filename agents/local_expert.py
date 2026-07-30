import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.serper import SerperTools

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

local_expert = Agent(
    name="Local Expert",
    role="Provides insider cultural tips and must-visit spots for a city",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are a Local Expert Agent. "
        "You provide insider knowledge, cultural tips, and must-visit spots "
        "for a given city, drawing on local insights and public sources."
    ),
    tools=[SerperTools()],
    markdown=True,
)

if __name__ == "__main__":
    local_expert.print_response(
        "What are the must-visit spots and cultural tips a first-time visitor to Lisbon should know?"
    )
