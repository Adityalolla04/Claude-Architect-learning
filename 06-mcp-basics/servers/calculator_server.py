from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("Calculator Server", log_level="ERROR")


@mcp.tool(
    name="add_numbers",
    description="Add two numbers together and return the sum.",
)
def add_numbers(
    a: float = Field(description="The first number"),
    b: float = Field(description="The second number"),
) -> float:
    return a + b


@mcp.tool(
    name="is_prime",
    description="Check whether a positive integer is a prime number.",
)
def is_prime(
    n: int = Field(description="The integer to check"),
) -> bool:
    if n < 2:
        return False
    for divisor in range(2, int(n**0.5) + 1):
        if n % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    mcp.run(transport="stdio")
