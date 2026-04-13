from __future__ import annotations

import asyncio
from typing import Any

from mcp.client.session_group import ClientSessionGroup, StreamableHttpParameters
from mcp.types import TextContent


def _content_to_text(content: list[Any]) -> str:
    # MCP tool calls can return mixed content types; for this basic demo, we
    # only expect `TextContent`.
    parts: list[str] = []
    for item in content:
        if isinstance(item, TextContent) and item.text is not None:
            parts.append(item.text)
        else:
            parts.append(repr(item))
    return "\n".join(parts)


async def run() -> None:
    server_url = "http://127.0.0.1:8000/mcp"

    async with ClientSessionGroup() as group:
        session = await group.connect_to_server(StreamableHttpParameters(url=server_url))

        list_result = await session.list_tools()
        tool_names = [t.name for t in list_result.tools]
        print("Tools available:", tool_names)

        call_result = await session.call_tool("add", {"a": 2, "b": 3})
        print("add(2, 3) result:", _content_to_text(call_result.content))


if __name__ == "__main__":
    asyncio.run(run())

