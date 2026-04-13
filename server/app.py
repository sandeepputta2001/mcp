from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from server.mcp_server import mcp

#
# Important:
# We mount the MCP StreamableHTTP ASGI app under FastAPI, but we also start the
# MCP session manager in FastAPI's lifespan (Starlette mount doesn't reliably
# run the mounted ASGI lifespan in this setup).
#
mcp_asgi_app = mcp.streamable_http_app()


@asynccontextmanager
async def lifespan(_: FastAPI):
    async with mcp.session_manager.run():
        yield


app = FastAPI(title="MCP FastAPI Server", lifespan=lifespan)


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


app.mount("/", mcp_asgi_app)

