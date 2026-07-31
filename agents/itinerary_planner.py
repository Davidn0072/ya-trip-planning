import math
import os
import sys

import requests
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


def _geocode(place: str) -> tuple[float, float]:
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": place, "format": "json", "limit": 1},
        headers={"User-Agent": "TripPlanningAgent/1.0"},
    )
    results = response.json() if response.ok else []
    if not results:
        raise ValueError(f"Could not find coordinates for {place}")
    return float(results[0]["lat"]), float(results[0]["lon"])


def calculate_distance_km(place_a: str, place_b: str) -> str:
    """Calculate the straight-line (great-circle) distance in km between two places.

    Useful for sequencing a day's attractions by geographic closeness. This
    is an "as the crow flies" distance, not an actual walking route.

    Args:
        place_a: Name of the first place, e.g. "Belem Tower, Lisbon".
        place_b: Name of the second place, e.g. "Alfama, Lisbon".
    """
    try:
        lat1, lon1 = _geocode(place_a)
        lat2, lon2 = _geocode(place_b)
    except ValueError as exc:
        return str(exc)

    earth_radius_km = 6371
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )
    distance = earth_radius_km * 2 * math.asin(math.sqrt(a))
    return f"Straight-line distance between {place_a} and {place_b}: {distance:.2f} km."


def get_walking_route(place_a: str, place_b: str) -> str:
    """Get the real walking distance and time between two places.

    Uses the free public OSRM routing server (routing.openstreetmap.de). If
    it is unavailable, falls back to the straight-line distance instead of
    failing.

    Note: the router.project-osrm.org demo server's foot profile has a known
    bug where it returns car-like speeds, so routing.openstreetmap.de is
    used instead - verified to return realistic walking speeds.

    Args:
        place_a: Name of the first place, e.g. "Belem Tower, Lisbon".
        place_b: Name of the second place, e.g. "Alfama, Lisbon".
    """
    try:
        lat1, lon1 = _geocode(place_a)
        lat2, lon2 = _geocode(place_b)
        response = requests.get(
            f"https://routing.openstreetmap.de/routed-foot/route/v1/foot/"
            f"{lon1},{lat1};{lon2},{lat2}",
            params={"overview": "false"},
            timeout=10,
        )
        response.raise_for_status()
        route = response.json()["routes"][0]
        distance_km = route["distance"] / 1000
        duration_min = route["duration"] / 60
        return (
            f"Walking route from {place_a} to {place_b}: "
            f"{distance_km:.2f} km, about {duration_min:.0f} minutes."
        )
    except (requests.RequestException, KeyError, IndexError, ValueError):
        return (
            "Real walking route unavailable right now, using straight-line "
            "estimate instead. " + calculate_distance_km(place_a, place_b)
        )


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
        "Prefer the walking route tool to check real walking distance and "
        "time between attractions so each day's activities are grouped in "
        "a geographically sensible order, not scattered across the city; "
        "use the straight-line distance tool only as a quick rough check. "
        "When the user asks to save or sync the plan, add each day's "
        "main activity to their Google Calendar."
    ),
    tools=[add_event_to_calendar, calculate_distance_km, get_walking_route],
    markdown=True,
)

if __name__ == "__main__":
    itinerary_planner.print_response(
        "Build a 3-day itinerary for a first-time visitor to Lisbon who "
        "enjoys history, local food, and walking (not big on nightlife)."
    )
