import sys

from dotenv import load_dotenv
from agno.models.openai import OpenAIChat
from agno.team import Team

from destination_researcher import destination_researcher
from local_expert import local_expert
from itinerary_planner import itinerary_planner
from budget_advisor import budget_advisor
from booking_assistant import booking_assistant

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

trip_planning_team = Team(
    name="Trip Planning Team",
    mode="coordinate",
    model=OpenAIChat(id="gpt-4o"),
    members=[
        destination_researcher,
        local_expert,
        itinerary_planner,
        budget_advisor,
        booking_assistant,
    ],
    instructions=(
        "You coordinate a group trip planning request end to end: "
        "first compare destinations, then gather local tips for the chosen "
        "city, then build a day-by-day itinerary, then estimate the budget, "
        "and finally suggest bookable flight and hotel options. "
        "Combine all the members' findings into one clear final plan."
    ),
    markdown=True,
)

#if __name__ == "__main__":
#    trip_planning_team.print_response(
#        "Plan a 3-day group trip to Lisbon for 2 people departing from New "
#        "York, with an interest in history and local food, on a mid-range budget. "
#        "Also tell me the current weather in Lisbon, and convert the total "
#        "estimated budget from USD to ILS."
#    )

if __name__ == "__main__":
    trip_planning_team.print_response(
        "Compare Lisbon, Rome, and Barcelona for a 3-day trip for 2 people "
        "departing from New York, considering history, local food, weather, "
        "and a mid-range budget. After choosing the most suitable destination, "
        "build the complete trip plan, including local tips, a day-by-day "
        "itinerary, estimated budget, and flight and hotel options. "
        "Also convert the estimated budget from USD to ILS."
    )
