import os
import sys

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

load_dotenv()

CALENDAR_SCOPES = ["https://www.googleapis.com/auth/calendar.events"]


def add_event_to_calendar(summary: str, date: str, description: str = "") -> str:
    """Add an all-day event to the user's Google Calendar.

    Args:
        summary: Short title of the event, e.g. "Visit Belem Tower".
        date: The event date in YYYY-MM-DD format.
        description: Optional longer description of the event.
    """
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", CALENDAR_SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", CALENDAR_SCOPES
            )
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token_file:
            token_file.write(creds.to_json())

    service = build("calendar", "v3", credentials=creds)
    event = {
        "summary": summary,
        "description": description,
        "start": {"date": date},
        "end": {"date": date},
    }
    created_event = service.events().insert(calendarId="primary", body=event).execute()
    return f"Added '{summary}' on {date} to your Google Calendar: {created_event.get('htmlLink')}"


itinerary_planner = Agent(
    name="Itinerary Planner",
    role="Builds a day-by-day trip schedule from preferences and prior research",
    model=OpenAIChat(id="gpt-4o"),
    description=(
        "You are an Itinerary Planner Agent. "
        "You design a customized day-by-day schedule for a trip, "
        "organizing activities based on the traveler's preferences "
        "and the destination and local-tips research already gathered. "
        "When the user asks to save or sync the plan, add each day's "
        "main activity to their Google Calendar."
    ),
    tools=[add_event_to_calendar],
    markdown=True,
)

if __name__ == "__main__":
    itinerary_planner.print_response(
        "Build a 3-day itinerary for a first-time visitor to Lisbon who "
        "enjoys history, local food, and walking (not big on nightlife)."
    )
