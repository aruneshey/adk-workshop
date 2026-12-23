# Workshop guide

Build your first AI agent, one step at a time. You ask, "What time is it in Montreal?"
and the agent uses a tool to answer. Then you give it a cafe menu.

To run the finished agent instead, see the [quick start](README.md#quick-start).

## What you'll learn

- What an agent is, and how it uses a tool
- How to set up Python, ADK and a Gemini API key
- How to build an agent and run it in the terminal and the browser
- How to import a tool from another folder, and give your agent data from a JSON file

## What you need

- A Mac or Windows laptop
- [Python 3.11 or later](https://www.python.org/downloads/) (on Windows, tick "Add to PATH")
- A code editor
- A Google account, for a [Gemini API key](https://aistudio.google.com/apikey)

## How it works

```mermaid
sequenceDiagram
    participant You
    participant ADK as ADK (your laptop)
    participant Gemini
    You->>ADK: What time is it in Montreal?
    ADK->>Gemini: Question, instruction and list of tools
    Gemini->>ADK: Please run get_current_time("America/Toronto")
    Note over ADK: Runs the function
    ADK->>Gemini: 06:45 PM
    Gemini->>ADK: Writes the answer
    ADK->>You: It's 6:45 PM in Montreal.
```

Gemini chooses the tool, but ADK runs it on your laptop.

Gemini knows that Montreal uses the `America/Toronto`
timezone, but it can't see a clock. Your function can.

## Meet the ADK library

A **library** is code someone else wrote that you can use. ADK is Google's
library for building agents. Your code starts by borrowing one thing from it:

```python
from google.adk.agents.llm_agent import Agent
```

Read it like an address, from the biggest place to the smallest:


| Part         | What it is                                                                 |
| -------------- | ---------------------------------------------------------------------------- |
| `google.adk` | The ADK library, which you get with `pip install google-adk`               |
| `agents`     | The folder of agent code inside it                                         |
| `llm_agent`  | The file for agents that use an AI model. LLM means "large language model" |
| `Agent`      | The blueprint you use to make your own agent                               |

You set these when you make an agent:


| You write     | What it's for                                                                          |
| --------------- | ---------------------------------------------------------------------------------------- |
| `name`        | The agent's name. This is the only one ADK always requires                             |
| `model`       | Which AI model does the thinking                                                       |
| `description` | What the agent does, in one line. Other agents use it to decide when to hand over work |
| `instruction` | How the agent should behave                                                            |
| `tools`       | The functions it can use                                                               |

**What ADK handles for you**

- Describes your function to Gemini, using its name, its inputs and the text in `"""`
- Sends your question to Gemini and reads the reply
- Runs your function when Gemini asks for it, and sends the result back
- Remembers the conversation while you chat
- Gives you the terminal chat (`adk run`) and the browser page (`adk web`)

Gemini does the thinking. ADK can't tell
whether your function's result is right. If your laptop's clock is wrong, the
agent's answer will be wrong too.

`Agent` is a short name for `LlmAgent`, so you may see either one in other examples.

## Build it yourself

### 1. Set up the project

Start outside this repo, so you don't overwrite the finished version.

Make a project folder (Mac and Windows):

```bash
mkdir adk-workshop
cd adk-workshop
```

Open the folder in your code editor. Create a file named `requirements.txt` with
these two lines, then save:

```text
google-adk>=2.17,<3
tzdata
```

This file lists the libraries your project needs. `tzdata` is the list of the
world's timezones, which Windows needs.

Now install them. Mac (Terminal):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (Command Prompt):

```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

### 2. Create the agent

Create a key in [Google AI Studio](https://aistudio.google.com/apikey) and copy it. Then run:

```bash
adk create my_agent
```

Type `1` for a Gemini model, then `1` for Google AI, then enter your key.
The key shows on screen, so stop sharing your screen first.

### 3. Add the code

Replace everything in `my_agent/agent.py` with this, then save:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

from google.adk.agents.llm_agent import Agent

def get_current_time(timezone: str) -> dict:
    """Returns the current time in a timezone, such as America/Toronto."""
    now = datetime.now(ZoneInfo(timezone))
    return {"status": "success", "timezone": timezone, "time": now.strftime("%I:%M %p")}

root_agent = Agent(
    model="gemini-flash-latest",
    name="root_agent",
    description="Tells the current time in a city.",
    instruction="You tell the time in cities. Work out the city's timezone, then use the get_current_time tool.",
    tools=[get_current_time],
)
```

### 4. Run it

Run these from `adk-workshop`, not from inside `my_agent`.

In the terminal (type `exit` to stop):

```bash
adk run my_agent
```

In the browser (press Ctrl+C in the terminal to stop):

```bash
adk web --port 8000
```

Open [http://localhost:8000](http://localhost:8000), choose `my_agent` and ask:
"What time is it in Montreal?"

### 5. Add a cafe menu from another folder

Now give the agent some data, and a second tool that lives in its own folder:

```text
my_agent/
├── agent.py          the agent
├── data/
│   └── menu.json     the data
└── tools/
    └── menu.py       the function that reads the data
```

1. In your code editor, make the folders `data` and `tools` inside `my_agent`.
2. Copy in [`data/menu.json`](my_agent/data/menu.json) and
   [`tools/menu.py`](my_agent/tools/menu.py) from this repo.
3. In `agent.py`, add this line under the other imports:

   ```python
   from .tools.menu import get_menu
   ```
4. Change the `description`, `instruction` and `tools` lines to these:

   ```python
       description="Helps cafe customers with the menu and the time.",
       instruction="You help cafe customers. For the time, work out the city's timezone, then use get_current_time. For food and prices, use get_menu. If an item isn't on the menu, say we don't have it.",
       tools=[get_current_time, get_menu],
   ```

Read the import from left to right: start in this folder (`.`), go into the
`tools` folder, open the `menu` file, and borrow `get_menu`.

### 6. Try these prompts

Stop the agent and run it again. Gemini words its answers differently each time,
but the facts should match:

| Ask | You should get |
| --- | --- |
| Hi, what can you do? | Help with the menu and the time |
| What time is it in Montreal? | The real time now |
| How much is a latte? | $5.25 |
| And if I buy two? | $10.50. It remembers you asked about a latte |
| Do you sell pizza? | It isn't on the menu |
| What's vegan for under 4 dollars? | Green tea, $3.75 |
| How much for a latte and a banana bread? | $10.00 |
| What time is it in Tokyo, and how much is a green tea? | Tokyo's time and $3.75, using both tools |

`get_menu` searches the item names, so use the names on the menu. "Coffee" finds
nothing, because no item has that word in its name.

Then change the latte's price in `menu.json` and ask for it again. You get the new price without
changing any code. An app with lots of data, or many people changing it, would use
a database instead of a JSON file.

## Keep your key private

Your key is in `my_agent/.env`. Never commit that file or share it.
If a key leaks, delete it in Google AI Studio and create a new one.

## If something breaks


| Problem                            | Fix                                                                             |
| ------------------------------------ | --------------------------------------------------------------------------------- |
| `python` not found on Windows      | Use `py -m venv .venv`                                                          |
| Python is older than 3.11          | Install a newer version, then create `.venv` again                              |
| `adk` not found                    | Activate `.venv` again, then run `pip install -r requirements.txt`                     |
| API key error                      | Check the `GOOGLE_API_KEY=` line in `my_agent/.env`                             |
| Agent missing in the browser       | Run `adk web` from the folder that contains `my_agent`                          |
| `No time zone found`               | Run `pip install tzdata`                                                        |
| `No module named 'my_agent.tools'` | Check that `menu.py` is in `my_agent/tools/`                                    |
| `JSONDecodeError`                  | Check the commas and quotes in `menu.json`. The last item has no comma after it |
| Port 8000 is busy                  | Use `adk web --port 8001`                                                       |
| Quota or rate limit error          | Wait a minute and try again                                                     |
