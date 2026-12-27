# 🏦 ADK Finance Assistance Agent

Build an AI finance assistant with Google's Agent Development Kit (ADK), one step at a time.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![ADK](https://img.shields.io/badge/Google-ADK-4285F4?logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Model-Gemini%20Flash-8E75B2)

📚 [Big Picture](#big-picture) · [Roadmap](#roadmap) · [Setup](#setup) · [Step 1](#step-1-basic-agent) · [Step 2](#step-2-add-a-tool) · [Step 3](#step-3-multi-agent) · [Step 4](#step-4-pin-protected-balance) · [Troubleshooting](#troubleshooting)

---

## 🌍 Big Picture

```mermaid
flowchart LR
    U([👤 User]) <--> W[💻 ADK Web]
    W <--> M{{🤖 Finance Assistant}}
    M <--> T[🔧 get_balance]
    T <--> D[(📒 Sample customers)]
    M <--> I{{📈 Investment Agent}}
    I <--> G[🔎 Google Search]
```

## 🗺️ Roadmap

```mermaid
flowchart LR
    A[1️⃣ Basic agent] --> B[2️⃣ Custom tool] --> C[3️⃣ Two agents] --> D[4️⃣ PIN check]
```

| Step | You add | The agent can |
|:---:|---|---|
| 1 | `LlmAgent` | Answer general finance questions |
| 2 | A Python function | Read salary and expenses |
| 3 | A second agent | Search for live information |
| 4 | PIN verification | Show a balance only with the right PIN |

---

## 🚀 Setup

You need **Python 3.10+** and a [Google API key](https://aistudio.google.com/app/apikey).

```mermaid
flowchart LR
    A[Create .venv] --> B[Activate] --> C[Install] --> D[Add API key] --> E[adk web]
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Mac / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**requirements.txt**
```txt
google-adk
python-dotenv
```

**.env** (never commit this file)
```bash
GOOGLE_API_KEY=your_api_key_here
```

## 📂 Project Structure

```text
Finance-agent_Customized/
├── finance_assistant_agent/
│   ├── __init__.py        # from . import agent
│   └── agent.py           # main agent (PIN-protected balance + sub-agent)
├── investment_plan_agent/
│   ├── __init__.py        # from . import agent
│   └── agent.py           # search agent (Google Search)
├── DOCUMENTATION.pdf
├── requirements.txt
├── .gitignore
├── .env                   # local only, not committed
└── README.md
```

---

## Step 1 · Basic Agent

```mermaid
flowchart LR
    U([👤 Question]) --> A{{🤖 Agent}} --> R([💬 Answer])
```

`finance_assistant_agent/agent.py`
```python
from google.adk.agents import LlmAgent

root_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-3.5-flash",
    description="A simple finance assistant.",
    instruction="You are a friendly finance assistant.",
)
```

| Part | Meaning |
|---|---|
| `name` | Unique name of the agent |
| `model` | Gemini model that does the thinking |
| `description` | What it does (other agents read this) |
| `instruction` | How it should behave |
| `root_agent` | The agent ADK starts with |

💬 Try: *"Explain Recurring Deposit"*

---

## Step 2 · Add a Tool

```mermaid
sequenceDiagram
    actor U as User
    participant A as Agent
    participant T as Tool
    U->>A: How can I save ₹15,000 a month?
    A->>T: get_user_personal_finance_details()
    T-->>A: salary, expenses, savings
    A-->>U: Personalised suggestions
```

```python
from google.adk.agents import LlmAgent

def get_user_personal_finance_details() -> dict:
    """Gets the user's salary, expenses and savings."""
    return {
        "salary": 50000,
        "expense": {
            "EMI": 25000,
            "Essentials": 5000,
            "Entertainment": 5000,
            "Shopping and Travel": 5000,
        },
        "savings": 10000,
    }

root_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-3.5-flash",
    instruction="You are a friendly finance assistant. "
                "Use your tool for the user's finance details.",
    tools=[get_user_personal_finance_details],
)
```

> 💡 The **docstring** tells the agent when to use the tool.

**Sample money split (₹50,000 salary)**

```mermaid
pie showData
    title Monthly salary
    "EMI" : 25000
    "Essentials" : 5000
    "Entertainment" : 5000
    "Shopping and Travel" : 5000
    "Savings" : 10000
```

---

## Step 3 · Multi-Agent

```mermaid
flowchart TD
    U([👤 User]) --> M{{🤖 Main Agent}}
    M -->|personal data| T[🔧 Finance details tool]
    M -->|live data| I{{📈 Investment Agent}}
    I --> G[🔎 google_search]
```

`investment_plan_agent/agent.py`
```python
from google.adk.agents import LlmAgent
from google.adk.tools import google_search

investment_plan_agent = LlmAgent(
    name="investment_plan_agent",
    model="gemini-2.5-flash",
    description="An investment plan assistant who can use Google Search to find latest information "
                "and assist users in creating a savings plan",
    instruction="""You are a friendly finance assistant.
        You can help analyse user's monthly spending and find out ways to
        reduce spending and increase savings to achieve their goal.

        ALWAYS use the google_search tool when asked about:
        - Stock prices (e.g., "Tesla stock price", "TSLA latest price")
        - Market data, financial news, or company information
        - ANY question containing words like "latest", "current", "today", "now", "recent"

        After searching, provide the factual data from the search results with specific numbers and sources.
    """,
    tools=[google_search],
)
```

In the main `agent.py`, add the second agent as a tool:

```python
from google.adk.tools.agent_tool import AgentTool
from investment_plan_agent.agent import investment_plan_agent

# inside LlmAgent(...)
tools=[AgentTool(investment_plan_agent), get_user_personal_finance_details]
```

💬 Try: *"Check SBI FD rates. If I invest ₹15,000 every month, can I reach ₹10 lakh in 3 years?"*

**Rough answer, assuming 7% a year (check current rates):**

| Monthly deposit | After 3 years | ₹10 lakh goal |
|---:|---:|:---:|
| ₹15,000 | about ₹6 lakh | ❌ |
| ₹25,000 | about ₹10 lakh | ✅ |

---

## Step 4 · PIN-Protected Balance

```mermaid
flowchart TD
    A([👤 What is my balance?]) --> B[🤖 Ask name and PIN]
    B --> C{PIN correct?}
    C -->|✅ Yes| D[💰 Show balance]
    C -->|❌ No| E[🚫 Wrong name or PIN]
```

The current `finance_assistant_agent/agent.py` implements this step:

```python
from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from investment_plan_agent.agent import investment_plan_agent

# Sample data: name -> (PIN, balance)
CUSTOMERS = {
    "arun":    ("1111", 84500),
    "priya":   ("2222", 152300),
    "karthik": ("3333", 23750),
    "divya":   ("4444", 310000),
    "ali":     ("5555", 67800),
    "sneha":   ("6666", 98200),
    "vignesh": ("7777", 45600),
    "lakshmi": ("8888", 225400),
    "rahul":   ("9999", 12900),
    "anitha":  ("1010", 176000),
}

def get_balance(name: str, pin: str) -> dict:
    """Returns a customer's balance if the name and PIN are correct."""
    customer = CUSTOMERS.get(name.strip().lower())
    if customer and customer[0] == pin.strip():
        return {"balance": customer[1]}
    return {"error": "Wrong name or PIN"}

root_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-3.5-flash",
    description="A simple finance assistant.",
    instruction="""You are a friendly finance assistant.
    - For balance questions, ask for name and PIN, then use get_balance.
    - Never guess a balance.
    - For stock prices, news or latest information, use investment_plan_agent.
    """,
    tools=[get_balance, AgentTool(investment_plan_agent)],
)
```

💬 Try: *"I'm Arun. What is my balance?"* then reply `1111`.

> ⚠️ Demo only. A real app must handle login outside the chat.

---

## 🎮 Run It

```bash
adk web                          # browser: http://localhost:8000
adk run finance_assistant_agent  # terminal
```

## 🛠 Troubleshooting

```mermaid
flowchart TD
    P{Problem?} -->|503 UNAVAILABLE| A[Wait and retry, or use gemini-2.5-flash-lite]
    P -->|Old behaviour| B[Save, restart adk web, New Session]
    P -->|requirements error| C[Use pip install -r requirements.txt]
```

---

## 🧠 Key Concepts

```mermaid
mindmap
  root((ADK))
    LLM Agent
      Understands and decides
    Tools
      Python functions
      google_search
      AgentTool
    Multi-Agent
      Each agent has one job
    Instructions
      Guide behaviour
    root_agent
      Entry point
```

## 🌱 Next Steps

- [ ] Store data in a database
- [ ] Add tax and insurance agents
- [ ] Add expense tracking and charts
- [ ] Add proper login

## 📚 Resources

- [ADK Documentation](https://google.github.io/adk/)
- [Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
- [Video Tutorial](https://youtu.be/OA6y5JoEjGs)

## 👨‍💻 Author & Credits

Built & customized by **Shriram Sivanesan**

- Portfolio: [shriram.dexoshouse.com](https://shriram.dexoshouse.com)
- GitHub: [@Shriramsivanesan30](https://github.com/Shriramsivanesan30)

---

**Happy Coding! 🎉** For educational use.
