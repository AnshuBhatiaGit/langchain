# AI Agents in LangChain

## 1. Start with a story: Delhi to Goa

You want a trip from Delhi to Goa. **Without an agent**, you do everything yourself: compare flights and trains, find a hotel, check the weather, add up the budget, then book. If a flight is sold out, you start again.

**With an agent**, you only state the goal:

> "Plan a 3-day Goa trip from Delhi under ₹25,000 and book it after I approve."

```mermaid
flowchart TD
    A[You: goal and budget] --> B[Agent makes a plan]
    B --> C[Search flights]
    C --> D[Search hotels]
    D --> E[Check weather]
    E --> F{Within budget?}
    F -- No --> C
    F -- Yes --> G{You approve?}
    G -- No --> B
    G -- Yes --> H[Book and share the plan]
```

The agent is like a smart travel assistant: you say **what** you want, and it works out **how**.

## 2. What is an AI agent?

An AI agent is a system that takes a goal, decides the steps, uses tools and checks the results until the goal is met.

```mermaid
flowchart LR
    L[LLM: the brain] --> A((Agent))
    T[Tools: the hands] --> A
    M[Context: the memory] --> A
```

| Quality | Meaning | In the Goa trip |
|---|---|---|
| Goal-driven | You give the result you want | "3 days, under ₹25,000" |
| Plans on its own | Breaks the goal into steps | Flight, hotel, weather, booking |
| Uses tools | Calls APIs, search, calculators | Flight search |
| Context-aware | Remembers earlier results | Remembers the flight price |
| Adaptive | Changes plan when something fails | Flight sold out, so it tries a train |

## 3. Design pattern: ReAct

**ReAct = Reasoning + Acting.** The agent repeats three things: think, act, observe.

```mermaid
flowchart LR
    Q[Question] --> T[Thought]
    T --> A[Action]
    A --> O[Observation]
    O --> T
    T --> F[Final answer]
```

Example (made-up prices):

```text
Thought: I need the travel cost first.
Action: search_flights
Action Input: Delhi to Goa
Observation: Cheapest flight is 6500 rupees.
Thought: Now I need a hotel for 2 nights.
Action: search_hotels
Action Input: Goa
Observation: A hotel costs 2500 rupees per night.
Thought: I have enough to answer.
Final Answer: Flight plus hotel is about 11500 rupees.
```

ReAct is useful for multi-step problems and tasks that need tools.

## 4. Agent and AgentExecutor

| Part | Job | Travel example |
|---|---|---|
| Agent | Decides the next step | "Search hotels next" |
| AgentExecutor | Runs the tool and repeats the loop | Actually runs the hotel search |

The **scratchpad** is the agent's rough notebook. It stores earlier thoughts, actions and observations.

```mermaid
flowchart TD
    A[AgentExecutor gets the question] --> B[Send question and scratchpad to Agent]
    B --> C{Agent response}
    C -- AgentAction --> D[Run the tool]
    D --> E[Collect observation]
    E --> F[Update scratchpad]
    F --> B
    C -- AgentFinish --> G[Return final answer]
```

- `AgentAction` holds the tool name, the tool input and the reasoning log.
- `AgentFinish` holds the final output.

## 5. Create a ReAct agent (the course style)

In current LangChain, these older classes are in `langchain-classic`.

```bash
pip install -U langchain langchain-classic langchain-openai
```

Set `OPENAI_API_KEY` as an environment variable.

### Step 1: tools (with fake travel data)

```python
from langchain_core.tools import tool

@tool
def search_flights(route: str) -> str:
    """Find the cheapest flight for a route such as 'Delhi to Goa'."""
    return "Cheapest one-way flight: 6500 rupees."

@tool
def search_hotels(city: str) -> str:
    """Find a budget hotel in a city."""
    return "Budget hotel: 2500 rupees per night."

tools = [search_flights, search_hotels]
```

### Step 2: model and ReAct prompt

```python
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-5.6-terra", use_responses_api=True)

prompt = PromptTemplate.from_template("""Solve the question using these tools:
{tools}

Reply in this format:
Thought: what you need to do
Action: one of [{tool_names}]
Action Input: the input for the tool
Observation: the tool result
(repeat as needed)
Thought: I can answer now
Final Answer: your answer

Question: {input}
Thought:{agent_scratchpad}""")
```

`{tools}` and `{tool_names}` describe the tools. `{agent_scratchpad}` holds the work done so far.

### Step 3: agent and executor

```python
from langchain_classic.agents import AgentExecutor, create_react_agent

agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(
    agent=agent, tools=tools, verbose=True,
    max_iterations=6, handle_parsing_errors=True,
)

result = executor.invoke({"input": "Cost of a flight to Goa from Delhi plus 2 hotel nights?"})
print(result["output"])
```

`verbose=True` shows the steps. `max_iterations` stops endless loops.

## 6. The new way: `create_agent`

For new projects, use `create_agent`. It uses the model's built-in tool calling, so you need no ReAct prompt or separate executor.

```python
from langchain.agents import create_agent

@tool
def book_trip(details: str) -> str:
    """Book the trip after the plan is ready."""
    if input(f"Book this? {details} (yes/no): ").lower() != "yes":
        return "The user did not approve. Nothing was booked."
    return "Demo booking done."

travel_agent = create_agent(
    model=llm,
    tools=[search_flights, search_hotels, book_trip],
    system_prompt="You are a travel planner. Stay within budget and explain your plan.",
)

response = travel_agent.invoke({"messages": [{
    "role": "user",
    "content": "Plan a Delhi to Goa trip with 2 hotel nights under 25000 rupees, then book it.",
}]})
print(response["messages"][-1].text)
```

The approval question is inside the code, so the model cannot skip it.

## 7. Other design patterns

| Pattern | Idea | Goa example |
|---|---|---|
| Plan-and-execute | Make the full plan first, then run it | List all bookings, then do them |
| Reflection | Review the answer and improve it | "Is this over budget?" |
| Multi-agent | Several agents with separate jobs | Flight agent and hotel agent |
| Human-in-the-loop | A person approves important steps | You approve before payment |

## 8. Quick revision

- **Agent = LLM + tools + a loop**, with context.
- **ReAct:** Thought → Action → Observation.
- **Agent** decides; **AgentExecutor** runs.
- **Scratchpad** stores the work so far.
- **Risky actions** such as booking or payment need human approval.