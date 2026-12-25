# MCP Vocabulary Card

Version-sensitive reference date: 2026-07-16

| Term | Plain-English meaning | Control question |
|---|---|---|
| Host | The AI application that runs the experience, such as a coding agent. | Which application is receiving the connected capability? |
| Client | The component inside the host that maintains a connection to one MCP server. | Which server is this client talking to? |
| Server | A program that exposes capabilities through MCP. | Who wrote it, what can it reach, and how is it removed? |
| Tool | A callable function the model may choose to invoke. | Is it read-only, reversible, authenticated, and approved? |
| Resource | Data a server makes available for reading. | Is the content trusted, confidential, or instruction-like? |
| Prompt | A server-provided reusable instruction template. | Should this server be allowed to influence instructions at all? |
| Transport | How messages move, commonly local stdio or remote Streamable HTTP. | Does the connection create network or local-process risk? |
| Scope | Where the connection configuration applies: local project, shared project, or user-wide. | Is the narrowest scope being used? |
| Capability negotiation | Initialization step where client and server declare supported features. | Did the connection expose only the intended capability? |
| Human approval | A control that lets a person deny tool use or sensitive action. | Is approval visible, informed, and still required? |

## Memory Rule

**Connection is capability, not trust.** A server can be technically compatible and still be unsafe, over-permissioned, deceptive, or unnecessary.
