# TripBuddy ✈️

**An AI-powered multi-agent travel planner built with LangGraph, LangChain, FastAPI, and Model Context Protocol (MCP).**

TripBuddy is an AI travel-planning application that coordinates specialized agents to help users plan trips. Given a natural-language travel request, a supervisor agent identifies the relevant tasks and routes them to specialist agents for flight information, accommodation research, weather, budget analysis, and itinerary generation.

The application also includes a **Human-in-the-Loop (HITL)** workflow, allowing users to review a generated itinerary, approve it, or provide feedback for revisions before receiving the final travel plan.

---

## ✨ Features

- **Multi-agent orchestration:** Uses LangGraph to coordinate specialized travel agents.
- **Intelligent task routing:** A supervisor analyzes travel requests and selects the agents required.
- **Input guardrails:** Checks whether incoming requests are related to travel planning.
- **Flight information:** Uses AviationStack MCP tools to retrieve airport and airline information and generate flight guidance.
- **Hotel research:** Uses Tavily search to retrieve accommodation-related information.
- **Weather information:** Retrieves current weather and forecast data through a custom OpenWeather MCP server.
- **Budget analysis:** Evaluates trip affordability, estimated expenses, budget risks, and money-saving suggestions.
- **Itinerary generation:** Combines the outputs of specialist agents into a structured travel itinerary.
- **Human-in-the-Loop approval:** Allows users to approve a draft itinerary or request changes.
- **Persistent conversation state:** Uses PostgreSQL-backed LangGraph checkpointing to resume interrupted workflows.
- **Web interface:** Provides a FastAPI backend with Jinja2 templates and static frontend assets.

---

## 🏗️ Architecture

TripBuddy follows a supervisor-based multi-agent architecture.

```mermaid
flowchart TD
    A["User Travel Request"] --> B["FastAPI Backend"]
    B --> C["Input Guardrail"]
    C --> D["Supervisor Agent"]

    D --> E["Flight Agent"]
    D --> F["Hotel Agent"]
    D --> G["Weather Agent"]
    D --> H["Budget Agent"]

    E --> I["Itinerary Agent"]
    F --> I
    G --> I
    H --> I

    I --> J["Draft Itinerary"]
    J --> K{"Human Approval"}

    K -->|Approved| L["Final Agent"]
    K -->|Revision Feedback| L

    L --> M["Final Travel Plan"]
    C -->|Rejected| N["Guardrail Response"]

    O["MCP Servers and External APIs"] -.-> E
    O -.-> F
    O -.-> G
    P["Groq LLM"] -.-> D
    P -.-> I
    P -.-> L
    Q["PostgreSQL Checkpointer"] -.-> K
```

### Agent responsibilities

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Validates requests, extracts trip constraints, and selects specialist agents. |
| Flight Agent | Generates flight guidance using airport and airline information. |
| Hotel Agent | Searches for accommodation-related information using Tavily. |
| Weather Agent | Retrieves current weather and forecast information. |
| Budget Agent | Analyzes estimated costs, budget risks, and savings opportunities. |
| Itinerary Agent | Combines available information into a practical draft itinerary. |
| Human Approval Agent | Pauses the workflow for user approval or revision feedback. |
| Final Agent | Produces the final travel response using the human review. |

The itinerary agent is included in every valid travel-planning workflow.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14+ | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration and agent logic |
| Groq | LLM inference |
| Qwen | Language model used through Groq |
| FastAPI | Backend API |
| Jinja2 | HTML templating |
| Model Context Protocol (MCP) | Integration with external tools |
| Tavily | Web search and hotel research |
| AviationStack | Aviation-related data through MCP |
| OpenWeather | Current weather and forecast data |
| PostgreSQL | Persistent LangGraph checkpoint storage |
| Uvicorn | ASGI application server |

---

## 📁 Project Structure

```text
TripBuddy/
│
├── static/                  # Static frontend assets
│
├── templates/               # Jinja2 HTML templates
│
├── tools/
│   ├── flight_tool.py       # Flight and airport utilities
│   └── web_search.py        # Tavily search integration
│
├── app.py                   # LangGraph agents and workflow
├── main.py                  # FastAPI application and routes
├── mcp_client.py            # MCP client configuration and tools
├── weather_mcp_server.py    # Custom OpenWeather MCP server
│
├── .env                     # Environment variables (not committed)
├── .gitignore
├── .dockerignore
├── Dockerfile
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

---

## ⚙️ Getting Started

### 1. Prerequisites

Make sure you have:

- Python 3.14 or later
- PostgreSQL database
- [Groq API key](https://console.groq.com/)
- [Tavily API key](https://tavily.com/)
- [AviationStack API key](https://aviationstack.com/)
- [OpenWeather API key](https://openweathermap.org/api)
- [uv](https://docs.astral.sh/uv/) installed for the AviationStack MCP server

### 2. Clone the repository

```bash
git clone https://github.com/harshattri4586/TripBuddy.git

cd TripBuddy
```

### 3. Create a virtual environment

Using Python's built-in venv:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows CMD**

```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
DATABASE_URL=postgresql://username:password@localhost:5432/tripbuddy
```

Replace the placeholder values with your actual credentials.

**Important:**

- PostgreSQL must be running, and the specified database must exist.
- The application uses PostgreSQL for LangGraph checkpoint persistence.
- Do not commit your `.env` file or expose API keys publicly.
- The AviationStack MCP integration requires `uvx`, which is provided by the `uv` installation.

### 6. Run the application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The application should be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
http://127.0.0.1:8000/health
```

---

## 🔌 API Endpoints

### 1. Home

```http
GET /
```

Serves the TripBuddy web interface.

### 2. Generate a travel plan

```http
POST /api/travel
```

Example request:

```json
{
  "message": "Plan a 5-day trip to Tokyo from Delhi with a moderate budget."
}
```

You can optionally provide an existing `thread_id` when continuing a workflow.

The response includes:

- Generated answer or draft itinerary
- Thread ID
- Selected agents
- Trip constraints
- Flight, hotel, weather, and budget results
- Whether human approval is required

### 3. Approve or request itinerary revisions

```http
POST /api/travel/approve
```

Approve the draft:

```json
{
  "thread_id": "your_thread_id",
  "approved": true,
  "feedback": ""
}
```

Request revisions:

```json
{
  "thread_id": "your_thread_id",
  "approved": false,
  "feedback": "Reduce the overall budget and include more local experiences."
}
```

The same `thread_id` must be used to resume the corresponding workflow.

### 4. Health check

```http
GET /health
```

Returns the API health status and feature information.

---

## 🧠 Human-in-the-Loop Workflow

One of the important parts of TripBuddy is its human approval mechanism.

Instead of immediately returning an AI-generated itinerary as the final result, the workflow pauses after generating a draft.

The user can:

1. Review the proposed itinerary.
2. Approve the draft.
3. Reject the draft and provide revision feedback.
4. Receive a revised, polished travel plan.

LangGraph's interrupt and resume capabilities are used to implement this workflow, while PostgreSQL checkpointing preserves the execution state between requests.

---

## 🔗 MCP Integrations

TripBuddy uses the Model Context Protocol to connect its agents with external tools.

| MCP integration | Purpose |
|---|---|
| Tavily MCP | Web search for accommodation-related information |
| AviationStack MCP | Airport and airline information |
| Custom Weather MCP | Current weather and forecast information |

The custom weather server is implemented in `weather_mcp_server.py` using FastMCP.

It exposes:

- `get_current_weather(city)`
- `get_forecast(city)`

Each external integration requires its corresponding API credentials.

---

