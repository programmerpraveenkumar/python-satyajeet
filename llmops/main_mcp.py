
from fastmcp import FastMCP
# from fastapi import FastAPI
mcp = FastMCP("Student MCP Server")

@mcp.tool()
def add_numbers(a: int, b: int):
    """Add two numbers."""
    return a + b

@mcp.tool()
def get_student(name: str):
    """Get student information."""
    return {
        "name": name,
        "status": "Active"
    }

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000
    )
