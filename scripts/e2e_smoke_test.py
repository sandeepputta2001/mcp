from __future__ import annotations

import asyncio
import os
import signal
import subprocess
import sys
import time

import httpx


async def _wait_for_healthz(url: str, *, timeout_s: float = 10.0) -> None:
    deadline = time.time() + timeout_s
    async with httpx.AsyncClient() as client:
        while True:
            try:
                r = await client.get(url, timeout=0.5)
                if r.status_code == 200:
                    return
            except Exception:
                pass

            if time.time() > deadline:
                raise RuntimeError(f"Server did not become ready at {url}")
            await asyncio.sleep(0.25)


async def main() -> None:
    # Repo root (one level above `scripts/`).
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    server_host = "127.0.0.1"
    server_port = 8000
    healthz_url = f"http://{server_host}:{server_port}/healthz"

    # Ensure our repo root is on Python import path for `client.*` / `server.*`.
    if root not in sys.path:
        sys.path.insert(0, root)

    env = os.environ.copy()
    # Ensure our repo root is on PYTHONPATH so `server.*` and `client.*` imports work.
    env["PYTHONPATH"] = root + (":" + env["PYTHONPATH"] if "PYTHONPATH" in env else "")

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "server.app:app",
            "--host",
            server_host,
            "--port",
            str(server_port),
        ],
        cwd=root,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    try:
        await _wait_for_healthz(healthz_url)
        from client.mcp_client import run as client_run

        await client_run()
    finally:
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    asyncio.run(main())

