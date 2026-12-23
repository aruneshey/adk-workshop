![Workshop banner: Google Agent Development Kit for beginners, Wednesday, December 23, 6:30 to 7:30 PM ET, with Arunesh Choudhary, GDG organizer for Montreal and Windsor. Six Google Cloud certification badges: Cloud Architect, Data Engineer, Cloud Engineer, Data Practitioner, Generative AI Leader and Cloud Digital Leader](adk-workshop-banner.png)

# Google ADK for Beginners

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Built with Google ADK](https://img.shields.io/badge/Built%20with-Google%20ADK-17453d)](https://adk.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-f2b84b)](LICENSE)

A small cafe assistant that shows how AI agents work, built with Python, Gemini
and Google's Agent Development Kit (ADK).

[Quick start](#quick-start) · [Workshop guide](workshop.md) · [Troubleshooting](workshop.md#if-something-breaks)

## What it does

The agent answers questions by calling two Python functions, known as tools:

| Tool | What it does | Try asking |
| --- | --- | --- |
| `get_menu` | Finds items in the cafe menu, a JSON file | "How much is a latte?" |
| `get_current_time` | Gets the real time in any timezone | "What time is it in Montreal?" |

## Quick start

You need [Python 3.11 or later](https://www.python.org/downloads/) and a
[Gemini API key](https://aistudio.google.com/apikey).

**1. Get the code**

```bash
git clone https://github.com/aruneshey/adk-workshop.git
cd adk-workshop
```

**2. Install ADK**

Mac:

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

**3. Add your key**

Create a file named `my_agent/.env` with this line. Git ignores this file, so your key stays private.

```text
GOOGLE_API_KEY=your-key-here
```

**4. Run the agent**

```bash
adk run my_agent
```

To chat in the browser instead, run `adk web --port 8000` and open [localhost:8000](http://localhost:8000).

To build it yourself, follow the [workshop guide](workshop.md).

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

Gemini decides which tool to use. ADK runs it on your laptop and sends back the result.

## Project structure

```text
├── my_agent/
│   ├── agent.py          The agent and its clock tool
│   ├── data/menu.json    The cafe menu
│   └── tools/menu.py     The tool that reads the menu
├── requirements.txt      The Python libraries to install
└── workshop.md           The step-by-step guide
```

## About the host

**Arunesh Choudhary** organizes the Google Developer Group (GDG) chapters in Montreal
and Windsor, speaks at DevFests, and holds six Google Cloud certifications.

## Resources

- [ADK documentation](https://adk.dev/)
- [ADK Python quickstart](https://adk.dev/get-started/python/)
