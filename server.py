from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MyFirstServer")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def greet(name: str) -> str:
    """Say hello to a person."""
    return f"Hello, {name}!"

mcp.run(transport="stdio")