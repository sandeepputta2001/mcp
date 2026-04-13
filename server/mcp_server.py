from __future__ import annotations

from mcp.server.fastmcp import FastMCP

MCP_SERVER_NAME = "basic-fastapi-mcp-server"

mcp = FastMCP(
    name=MCP_SERVER_NAME,
    instructions=(
        "A minimal MCP server exposed over HTTP (StreamableHTTP) via FastAPI/Starlette. "
        "Includes a couple of example tools."
    ),
)


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@mcp.tool()
def echo(message: str) -> str:
    """Return the input message."""
    return message

