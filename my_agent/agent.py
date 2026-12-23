from datetime import datetime
from zoneinfo import ZoneInfo

from google.adk.agents.llm_agent import Agent

from .tools.menu import get_menu

def get_current_time(timezone: str) -> dict:
    """Returns the current time in a timezone, such as America/Toronto."""
    now = datetime.now(ZoneInfo(timezone))
    return {"status": "success", "timezone": timezone, "time": now.strftime("%I:%M %p")}

root_agent = Agent(
    model="gemini-flash-latest",
    name="root_agent",
    description="Helps cafe customers with the menu and the time.",
    instruction="You help cafe customers. For the time, work out the city's timezone, then use get_current_time. For food and prices, use get_menu. If an item isn't on the menu, say we don't have it.",
    tools=[get_current_time, get_menu],
)
