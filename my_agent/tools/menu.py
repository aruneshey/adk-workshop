import json
from pathlib import Path

MENU_FILE = Path(__file__).parent.parent / "data" / "menu.json"

def get_menu(name: str) -> dict:
    """Finds cafe menu items by name, such as latte. Use "" to get the whole menu."""
    menu = json.loads(MENU_FILE.read_text(encoding="utf-8"))
    items = [item for item in menu if name.lower() in item["name"].lower()]
    if not items:
        return {"status": "error", "message": f"{name} is not on the menu."}
    return {"status": "success", "items": items}
