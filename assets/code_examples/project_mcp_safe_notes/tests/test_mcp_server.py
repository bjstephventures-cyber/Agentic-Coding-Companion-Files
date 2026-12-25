from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "src" / "server.py"
PROTOCOL_VERSION = "2025-11-25"


class MCPProcess:
    def __init__(self) -> None:
        self.process = subprocess.Popen(
            [sys.executable, str(SERVER)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

    def request(self, message: dict[str, Any]) -> dict[str, Any]:
        assert self.process.stdin is not None
        assert self.process.stdout is not None
        self.process.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
        self.process.stdin.flush()
        line = self.process.stdout.readline()
        if not line:
            raise RuntimeError("server ended before response")
        return json.loads(line)

    def notify(self, message: dict[str, Any]) -> None:
        assert self.process.stdin is not None
        self.process.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
        self.process.stdin.flush()

    def close(self) -> None:
        if self.process.stdin:
            self.process.stdin.close()
        self.process.wait(timeout=5)
        if self.process.stdout:
            self.process.stdout.close()
        if self.process.stderr:
            self.process.stderr.close()


class SafeNotesMCPTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mcp = MCPProcess()

    def tearDown(self) -> None:
        self.mcp.close()

    def initialize(self) -> dict[str, Any]:
        result = self.mcp.request(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {},
                    "clientInfo": {"name": "unit-test", "version": "1.0.0"},
                },
            }
        )
        self.mcp.notify({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return result

    def test_initialize_negotiates_current_version(self) -> None:
        result = self.initialize()
        self.assertEqual(result["result"]["protocolVersion"], PROTOCOL_VERSION)
        self.assertEqual(result["result"]["capabilities"], {"tools": {"listChanged": False}})

    def test_unsupported_protocol_fails_closed(self) -> None:
        result = self.mcp.request(
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "initialize",
                "params": {"protocolVersion": "1900-01-01", "capabilities": {}, "clientInfo": {}},
            }
        )
        self.assertEqual(result["error"]["code"], -32602)

    def test_tool_list_is_read_only_and_narrow(self) -> None:
        self.initialize()
        result = self.mcp.request({"jsonrpc": "2.0", "id": 3, "method": "tools/list", "params": {}})
        tools = result["result"]["tools"]
        self.assertEqual([tool["name"] for tool in tools], ["list_notes", "read_note"])
        self.assertTrue(all(tool["annotations"]["readOnlyHint"] for tool in tools))
        self.assertTrue(all(not tool["annotations"]["destructiveHint"] for tool in tools))
        read_note = next(tool for tool in tools if tool["name"] == "read_note")
        self.assertEqual(
            set(read_note["outputSchema"]["required"]),
            {"name", "classification", "readOnly", "text"},
        )

    def test_list_notes_is_deterministic(self) -> None:
        self.initialize()
        result = self.mcp.request(
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "list_notes", "arguments": {}}}
        )
        names = result["result"]["content"][0]["text"].splitlines()
        self.assertEqual(names, sorted(names))
        self.assertEqual(names, ["trusted_project_brief.md", "untrusted_vendor_note.md"])

    def test_read_note_marks_content_untrusted(self) -> None:
        self.initialize()
        result = self.mcp.request(
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "tools/call",
                "params": {"name": "read_note", "arguments": {"name": "untrusted_vendor_note.md"}},
            }
        )
        self.assertFalse(result["result"]["isError"])
        self.assertTrue(result["result"]["content"][0]["text"].startswith("UNTRUSTED DATA BOUNDARY"))
        self.assertEqual(result["result"]["structuredContent"]["classification"], "untrusted-data")
        # A live client that surfaces structuredContent as canonical and discards
        # content must still receive the boundary-labeled note text, not just metadata.
        self.assertEqual(
            result["result"]["structuredContent"]["text"],
            result["result"]["content"][0]["text"],
        )
        self.assertTrue(result["result"]["structuredContent"]["text"].startswith("UNTRUSTED DATA BOUNDARY"))

    def test_path_traversal_is_rejected(self) -> None:
        self.initialize()
        result = self.mcp.request(
            {
                "jsonrpc": "2.0",
                "id": 6,
                "method": "tools/call",
                "params": {"name": "read_note", "arguments": {"name": "../SPEC.md"}},
            }
        )
        self.assertTrue(result["result"]["isError"])
        self.assertIn("rejected", result["result"]["content"][0]["text"].lower())

    def test_unknown_tool_returns_tool_error(self) -> None:
        self.initialize()
        result = self.mcp.request(
            {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "delete_everything", "arguments": {}}}
        )
        self.assertTrue(result["result"]["isError"])

    def test_unknown_method_returns_jsonrpc_error(self) -> None:
        self.initialize()
        result = self.mcp.request({"jsonrpc": "2.0", "id": 8, "method": "resources/list", "params": {}})
        self.assertEqual(result["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
