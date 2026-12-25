# Tools in LangChain

## 1. Intro

A large language model (LLM) can reason and write text, but by itself it cannot search the live web, run commands or call your APIs. **Tools** give it those abilities.

## 2. Overview

| Term | Meaning |
|---|---|
| Tool | A function an LLM can ask to use |
| Built-in tool | Ready-made by LangChain or its integrations |
| Custom tool | Written by you |
| Toolkit | A group of related tools |

## 3. What is a tool?

A tool is a Python function packaged with information the LLM can understand:

- `name` identifies the tool.
- `description` tells the LLM when to use it.
- `args` tells the LLM which inputs to send.

You run a tool with `.invoke()`. The LLM only requests the call; your code or agent executes it.

## 4. Built-in Tools

### DuckDuckGo Search

Searches the web, which is useful for current information.

```python
from langchain_community.tools import DuckDuckGoSearchRun

search_tool = DuckDuckGoSearchRun()
print(search_tool.invoke("top news in india today"))

print(search_tool.name)         # duckduckgo_search
print(search_tool.description)
print(search_tool.args)
```

### Shell Tool

Runs terminal commands.

```python
from langchain_community.tools import ShellTool

shell_tool = ShellTool()
print(shell_tool.invoke("ls"))
```

**Warning:** it has no safeguards by default. Use it only in a sandbox.

## 5. Custom Tools

Create your own tool when no built-in tool fits, for example to call your company's API, apply business rules or work with your database.

## 6. Create Custom Tools

### Method 1: `@tool` decorator

Write a function, add type hints and a docstring, then add `@tool`.

```python
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

print(multiply.invoke({"a": 3, "b": 5}))  # 15
print(multiply.name)         # multiply
print(multiply.description)  # Multiply two numbers
print(multiply.args)
```

The function name becomes the tool name, the docstring becomes the description and the type hints define the inputs.

### Method 2: `StructuredTool` with Pydantic

Gives each input its own description.

```python
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(description="The first number to multiply")
    b: int = Field(description="The second number to multiply")

def multiply_func(a: int, b: int) -> int:
    return a * b

multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput,
)

print(multiply_tool.invoke({"a": 3, "b": 3}))  # 9
```

### Method 3: `BaseTool` class

Gives the most control. Put the logic in `_run`. This uses `MultiplyInput` from Method 2.

```python
from typing import Type
from langchain_core.tools import BaseTool

class MultiplyTool(BaseTool):
    name: str = "multiply"
    description: str = "Multiply two numbers"
    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self, a: int, b: int) -> int:
        return a * b

multiply_tool = MultiplyTool()
print(multiply_tool.invoke({"a": 3, "b": 3}))  # 9
```

### Which one to use?

| Method | Use it for |
|---|---|
| `@tool` | Most simple tools |
| `StructuredTool` | Wrapping an existing function with a detailed schema |
| `BaseTool` | State, configuration or custom async |

## 7. Toolkits

A toolkit collects related tools so you can reuse them together.

```python
from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

class MathToolkit:
    def get_tools(self):
        return [add, multiply]

for t in MathToolkit().get_tools():
    print(t.name, "=>", t.description)
```