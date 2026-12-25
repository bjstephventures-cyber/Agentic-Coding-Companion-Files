# Safe Notes MCP Lab

This is a deliberately narrow, read-only MCP server for Chapters 11–13.

## Safety Boundary

- Local stdio transport only.
- Bundled fictional notes only.
- No credentials.
- No network access.
- No write, delete, shell, database, or deployment tool.
- Returned note text is labeled as data, not instructions.

The lab demonstrates a protocol connection. It does not prove that an arbitrary MCP server is trustworthy or that an MCP client is immune to prompt injection.

## Run the Automated Tests

```bash
python3 -m unittest discover -s tests -v
```

## Run the Probe

```bash
python3 src/client_probe.py
```

Expected result: initialization, tool discovery, note listing, note reading, and structured-content parity all report `PASS`.

## Optional Claude Code Configuration

Copy `mcp_config.example.json`, replace the placeholder with the absolute path to `src/server.py`, and use a local project you control. Current Claude Code commands and approval behavior change between versions, so check the official documentation first.

## Remove the Connection

For a Claude Code connection named `safe-notes`, the current documented removal pattern is:

```bash
claude mcp remove safe-notes
```

Confirm removal with:

```bash
claude mcp list
```

These two commands come from the Claude Code documentation read on 2026-07-16. They were not run as part of testing this package.
