# Safe Notes MCP Lab Specification

Version: 1.0.0
Protocol target: MCP 2025-11-25
Transport: local stdio
Status: Educational lab / not a production security control

## Purpose

Demonstrate the minimum lifecycle of a local MCP server without network access, credentials, write tools, or access outside a bundled notes directory.

## Allowed Capabilities

- Complete MCP initialization.
- List two read-only tools.
- List Markdown notes in `fixtures/notes/`.
- Read one named Markdown note.
- Return every note with an explicit data-boundary warning.

## Prohibited Capabilities

- Network requests.
- Shell execution.
- File writes.
- Reads outside `fixtures/notes/`.
- Environment-variable or credential access.
- Dynamic tool installation.
- Production or confidential data.

## Acceptance Criteria

1. `initialize` negotiates protocol version `2025-11-25`.
2. `tools/list` exposes only `list_notes` and `read_note`.
3. `list_notes` returns deterministic Markdown filenames.
4. `read_note` returns the selected note with an untrusted-data warning, present identically in both `content` and `structuredContent` so a live client that treats `structuredContent` as canonical still receives the labeled note text.
5. Path traversal is rejected.
6. Unknown tools return an MCP tool error.
7. The server writes only JSON-RPC messages to stdout.
8. All tests pass without third-party packages or network access.
