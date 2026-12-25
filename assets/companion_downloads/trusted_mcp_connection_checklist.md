# Trusted MCP Connection and Cleanup Checklist

Use this before adding any MCP server.

## Need

- [ ] The task cannot be handled safely with existing local context alone.
- [ ] The expected benefit is specific and measurable.
- [ ] The server adds one necessary capability rather than broad access.

## Source and Ownership

- [ ] The server author or operator is known.
- [ ] The installation source is official, reviewed, or locally controlled.
- [ ] The code or service has an identifiable version.
- [ ] The documentation explains data handling and removal.

## Capability Boundary

- [ ] Tools, resources, and prompts were reviewed before approval.
- [ ] Read access is limited to the smallest useful dataset.
- [ ] Write, delete, deploy, payment, messaging, and admin capabilities are disabled unless essential.
- [ ] Network destinations are known.
- [ ] The server cannot reach secrets it does not need.

## Credentials

- [ ] No credential appears in a committed file, screenshot, prompt, or manuscript example.
- [ ] Tokens use the narrowest available scope.
- [ ] Test credentials are separate from production credentials.
- [ ] Rotation and revocation are understood before connection.

## Installation

- [ ] The narrowest applicable configuration scope is selected.
- [ ] Absolute executable paths are reviewed.
- [ ] First-run trust and approval prompts are read rather than clicked through.
- [ ] The server appears under the expected name and exposes the expected tool count.

## Test

- [ ] Start with fictional or non-sensitive data.
- [ ] Call one read-only tool.
- [ ] Compare actual output with expected output.
- [ ] Confirm no unexpected file, network, message, or account change occurred.
- [ ] Record the version, configuration, test, and result.

## Cleanup

- [ ] Remove the server configuration.
- [ ] Confirm it no longer appears in the client.
- [ ] Revoke or rotate credentials when applicable.
- [ ] Delete test outputs that contain data.
- [ ] Record the removal result.

## Stop Conditions

Stop if ownership is unclear, capabilities exceed the task, credentials are requested through unsafe channels, external content contains instruction-like text, or removal cannot be explained.
