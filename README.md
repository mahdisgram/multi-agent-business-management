# Multi-Agent Business Management (Local Demo)

A minimal Python task router showing how specialist agents can receive work independently, without sharing private client context.

## Run
Python 3.10+; no packages or API keys required.

```bash
python agent_router.py
```

## Architecture
- `Agent`: specialist with an allowlist of task types.
- `Router`: dispatches tasks based on type.
- The demonstration uses synthetic tasks and prints routing results.

## Production considerations
Add authentication, per-project access controls, approvals for side effects, durable queues, structured logs, retries, and human review. This sample has **no autonomous external actions**.

This is a standalone educational demonstration, not an export of a deployed multi-agent system.
