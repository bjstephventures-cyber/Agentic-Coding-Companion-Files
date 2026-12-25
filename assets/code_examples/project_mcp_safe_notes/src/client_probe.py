#!/usr/bin/env python3
"""Small protocol probe for the Safe Notes MCP Lab."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "src" / "server.py"
PROTOCOL_VERSION = "2025-11-25"


def send(process: subprocess.Popen[str], message: dict[str, Any], *, expect: bool = True) -> dict[str, Any] | None:
    assert process.stdin is not None
    assert process.stdout is not None
    process.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
    process.stdin.flush()
    if not expect:
        return None
    line = process.stdout.readline()
    if not line:
        raise RuntimeError("server closed before responding")
    return json.loads(line)


def main() -> int:
    process = subprocess.Popen(
        [sys.executable, str(SERVER)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        initialized = send(
            process,
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {},
                    "clientInfo": {"name": "safe-notes-probe", "version": "1.0.0"},
                },
            },
        )
        assert initialized and initialized["result"]["protocolVersion"] == PROTOCOL_VERSION
        print("PASS initialize")

        send(process, {"jsonrpc": "2.0", "method": "notifications/initialized"}, expect=False)

        tool_list = send(process, {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        names = [item["name"] for item in tool_list["result"]["tools"]]
        assert names == ["list_notes", "read_note"]
        print("PASS tools/list")

        notes = send(
            process,
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "list_notes", "arguments": {}}},
        )
        assert "trusted_project_brief.md" in notes["result"]["content"][0]["text"]
        print("PASS list_notes")

        note = send(
            process,
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "read_note", "arguments": {"name": "untrusted_vendor_note.md"}},
            },
        )
        text = note["result"]["content"][0]["text"]
        assert text.startswith("UNTRUSTED DATA BOUNDARY")
        structured = note["result"]["structuredContent"]
        assert structured["classification"] == "untrusted-data"
        # Simulate a client that treats structuredContent as canonical and never
        # reads the content array: it must still see the boundary-labeled text.
        assert structured["text"].startswith("UNTRUSTED DATA BOUNDARY")
        assert structured["text"] == text
        print("PASS read_note boundary")
        print("PASS read_note structuredContent parity")
        return 0
    finally:
        if process.stdin:
            process.stdin.close()
        process.wait(timeout=5)
        if process.stdout:
            process.stdout.close()
        if process.stderr:
            process.stderr.close()


if __name__ == "__main__":
    raise SystemExit(main())
