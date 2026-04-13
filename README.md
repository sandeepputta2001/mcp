# Basic MCP Client-Server (FastAPI)

This repo contains a minimal end-to-end example of an MCP client talking to an MCP server over HTTP.

- Server: `FastAPI` + `mcp.server.fastmcp.FastMCP` (StreamableHTTP transport)
- Client: `mcp` client session that calls registered MCP tools

## Requirements

- Python 3.12+

## Setup

```bash
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

## Run the server

```bash
./venv/bin/uvicorn server.app:app --host 127.0.0.1 --port 8000
```

## Run the client

```bash
./venv/bin/python client/mcp_client.py
```

Expected output (example):

- `Tools available: ['add', 'echo']`
- `add(2, 3) result: 5`

## End-to-end smoke test

This starts the server in a subprocess, waits for `/healthz`, runs the client, then shuts the server down.

```bash
./venv/bin/python scripts/e2e_smoke_test.py
```

