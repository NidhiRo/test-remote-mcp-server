from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Test Remote MCP Server")

@mcp.tool(app=True)
def add(a: int, b: int) -> int:
    """
    Adds two number together

    Args: 
        a: first number
        b: second number

    Returns:
        Sum of a and b
    """
    return a + b

@mcp.tool(app=True)
def random_number(min_val: int, max_val: int) -> int:
    """
    Generates a random number within a range

    Args:
        min_val: Minium Value (default: 1)
        max_val: Maximum Value (default: 2)
    """
    return random.randint(min_val, max_val)

@mcp.resource("info://server")
def server_info() -> str:
    """
    Gets information about this server
    """
    info= {
        "name":"Simple Calculator Server",
        "version":"1.0.0",
        "description":  "a basic mcp server with Math tools",
        "tools": ["add", "random_number"],
        "author": "roph"
    }

    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)