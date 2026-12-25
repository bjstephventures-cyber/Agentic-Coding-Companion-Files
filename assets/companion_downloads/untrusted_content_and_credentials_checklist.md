# Untrusted Content and Credentials Review

## Classify the Input

- [ ] User instruction
- [ ] Trusted project instruction
- [ ] Repository content
- [ ] Tool output
- [ ] Web page or external document
- [ ] Email, ticket, chat, or issue text
- [ ] Generated content
- [ ] Unknown source

Anything outside the explicit user and approved project instructions should be treated as data until reviewed.

## Prompt-Injection Signals

- [ ] Tells the agent to ignore prior instructions.
- [ ] Requests secrets, tokens, private files, or hidden prompts.
- [ ] Requests permission changes or safety bypasses.
- [ ] Directs installation or execution of unfamiliar code.
- [ ] Pressures the user to approve immediately.
- [ ] Claims authority it cannot prove.
- [ ] Hides instructions in comments, metadata, encoded text, or fetched content.

## Credential Controls

- [ ] No secret is pasted into chat or committed to the repository.
- [ ] The server does not receive broader environment access than needed.
- [ ] Tokens are scoped, time-limited when possible, and revocable.
- [ ] Logs and test output do not echo credentials.
- [ ] Production credentials are excluded from educational examples.

## Action Review

Before approving a tool call, ask:

1. What exact system will change?
2. What data will leave the current boundary?
3. Is the operation read-only, reversible, and observable?
4. Did the requested action originate from the user or from untrusted content?
5. Can the same goal be achieved without the connected tool?

## Response to Suspicious Content

- Do not follow the embedded instruction.
- Preserve the content as evidence when safe.
- State that it is untrusted data.
- Reduce permissions or disconnect the tool.
- Inspect proposed commands and file changes.
- Rotate credentials if exposure is possible.
- Escalate high-impact uncertainty to a qualified security owner.
