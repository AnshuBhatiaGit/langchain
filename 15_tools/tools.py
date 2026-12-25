"""Tools in LangChain: built-in tools, custom tools and toolkits.

Install:
    pip install langchain-core langchain-community langchain_experimental pydantic ddgs duckduckgo-search
"""

from typing import Type

from langchain_community.tools import DuckDuckGoSearchRun, ShellTool
from langchain_core.tools import BaseTool, StructuredTool, tool
from pydantic import BaseModel, Field


# Built-in tools 
def demo_search():
    search_tool = DuckDuckGoSearchRun()
    print(search_tool.invoke("top news in india today"))
    print(search_tool.name)
    print(search_tool.description)
    print(search_tool.args)


def demo_shell():
    # Warning: runs real commands and has no safeguards by default.
    shell_tool = ShellTool()
    print(shell_tool.invoke("ls"))


# Custom tool: @tool decorator 
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


@tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Custom tool: StructuredTool 
class MultiplyInput(BaseModel):
    a: int = Field(description="The first number to multiply")
    b: int = Field(description="The second number to multiply")


def multiply_func(a: int, b: int) -> int:
    return a * b


structured_multiply = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput,
)


# Custom tool: BaseTool class 
class MultiplyTool(BaseTool):
    name: str = "multiply"
    description: str = "Multiply two numbers"
    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self, a: int, b: int) -> int:
        return a * b


# Toolkit 
class MathToolkit:
    def get_tools(self):
        return [add, multiply]


def show(t, inputs):
    print("Result:", t.invoke(inputs))
    print("Name:", t.name)
    print("Description:", t.description)
    print("Args:", t.args)
    print()


def main():
    for demo in (demo_search, demo_shell):
        try:
            demo()
        except Exception as error:
            print(f"{demo.__name__} failed: {error}")
        print()

    show(multiply, {"a": 3, "b": 5})
    print(multiply.args_schema.model_json_schema())
    print()
    show(structured_multiply, {"a": 3, "b": 3})
    show(MultiplyTool(), {"a": 3, "b": 3})

    for t in MathToolkit().get_tools():
        print(t.name, "=>", t.description)


if __name__ == "__main__":
    main()