# Tool Calling in LangChain

## The big idea

An LLM is good at understanding and writing language. It does not know today's price of an item in your shop, and it cannot read your database. Tool calling lets it **ask your program for help**.

Think of a restaurant:

| Restaurant | LangChain |
|---|---|
| The kitchen prepares a dish | **Tool creation** |
| The waiter gets the menu | **Tool binding** |
| The waiter writes an order slip | **Tool calling** |
| The kitchen cooks the order | **Tool execution** |
| The waiter serves it | **Final answer** |

The waiter never cooks. In the same way, **the LLM never runs your function**.

```text
Question → LLM → tool request → your code runs it → result → LLM → answer
```

## Setup

```bash
pip install -U langchain langchain-openai
```

Set `OPENAI_API_KEY` as an environment variable. Never type keys into your code.

The examples build on each other, so run them in order.

## 1. Tool creation

Our example is a small fruit shop.

```python
from langchain_core.tools import tool

PRICES = {"apple": 30, "banana": 8, "mango": 60}  # rupees per piece

@tool
def get_price(fruit: str) -> int:
    """Get the price in rupees of one fruit: apple, banana or mango."""
    return PRICES[fruit.lower()]

print(get_price.invoke({"fruit": "mango"}))  # 60
```

A good tool has a clear name, type hints and a docstring that says **when and how** to use it.

## 2. Tool binding

Binding shows the LLM the menu of tools.

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-5.6-terra", use_responses_api=True)
llm_with_tools = llm.bind_tools([get_price])
```

Binding runs nothing. It only sends each tool's name, description and input schema along with your messages.

## 3. Tool calling

```python
from langchain_core.messages import HumanMessage

messages = [HumanMessage("How much is one mango?")]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

print(ai_message.tool_calls)
```

You will see something like this:

```python
[{'name': 'get_price', 'args': {'fruit': 'mango'}, 'id': 'call_abc', 'type': 'tool_call'}]
```

This is only a **request**. If you ask "Hello!", the list will normally be empty.

## 4. Tool execution

```python
for call in ai_message.tool_calls:
    messages.append(get_price.invoke(call))  # adds a ToolMessage

answer = llm_with_tools.invoke(messages)
print(answer.text)  # e.g. "One mango costs ₹60."
```

The order of messages matters:

| Message | Contains |
|---|---|
| `HumanMessage` | Your question |
| `AIMessage` | The tool request |
| `ToolMessage` | The result, linked by `tool_call_id` |
| `AIMessage` | The final answer |

## 5. Two tools where one depends on the other

Question: "What is the cost of 5 mangoes?"

The total needs the price first. We do not want the LLM to guess the price, so we hide that input with `InjectedToolArg`.

```python
from typing import Annotated
from langchain_core.tools import InjectedToolArg

@tool
def total_cost(quantity: int, price: Annotated[int, InjectedToolArg]) -> int:
    """Calculate the total cost for a quantity of fruit."""
    return quantity * price
```

The LLM sees only `quantity`. Your code fills in `price`.

```python
llm_with_tools = llm.bind_tools([get_price, total_cost])
messages = [HumanMessage("What is the cost of 5 mangoes?")]
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)
price = None

while ai_message.tool_calls:
    for call in ai_message.tool_calls:
        if call["name"] == "get_price":
            result = get_price.invoke(call)
            price = int(result.content)
        else:
            args = {**call["args"], "price": price}
            result = total_cost.invoke({**call, "args": args})
        messages.append(result)

    ai_message = llm_with_tools.invoke(messages)
    messages.append(ai_message)

print(ai_message.text)  # e.g. "5 mangoes cost ₹300."
```

This simple version assumes one fruit per question, with the price requested before the total.

## 6. AI agent

In the examples above, you wrote the loop. An **agent** writes it for you.

```python
from langchain.agents import create_agent

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers, such as price and quantity."""
    return a * b

agent = create_agent(model=llm, tools=[get_price, multiply])
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Cost of 5 mangoes?"}]}
)
print(response["messages"][-1].text)
```

Here the LLM passes the price itself, so no injected argument is used.

| Manual tool calling | Agent |
|---|---|
| You control every step | The loop is automatic |
| Good for learning and strict workflows | Good for multi-step tasks |

## Common mistakes

| Mistake | Fix |
|---|---|
| Thinking `bind_tools` runs the tool | Execute the tool calls yourself or use an agent |
| Vague docstring | Say clearly what the tool does |
| Sending a `ToolMessage` without the earlier `AIMessage` | Keep both in the history, in order |
| Expecting `.text` to hold an answer during a tool request | Check `.tool_calls` first |
| Letting the model run risky actions freely | Validate inputs and ask for approval |

## Quick revision

**Binding vs calling?** Binding tells the LLM what exists. Calling is the LLM asking to use one.

**Who executes a tool?** Your code or the agent.

**Why `tool_call_id`?** It matches each result to its request.

**Why `InjectedToolArg`?** To supply a value the LLM should not fill.

## Practice

1. Add `orange` to the shop.
2. Create a `discount` tool that takes 10% off a total.
3. Make `get_price` return a helpful message for an unknown fruit, and update its return type.