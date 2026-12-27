from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from investment_plan_agent.agent import investment_plan_agent


CUSTOMERS = {
    "arun":     ("1111", 84500),
    "priya":    ("2222", 152300),
    "karthik":  ("3333", 23750),
    "divya":    ("4444", 310000),
    "ali":      ("5555", 67800),
    "sneha":    ("6666", 98200),
    "vignesh":  ("7777", 45600),
    "lakshmi":  ("8888", 225400),
    "rahul":    ("9999", 12900),
    "anitha":   ("1010", 176000),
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