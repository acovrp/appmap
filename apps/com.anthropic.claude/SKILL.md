---
name: app-claude
description: Drive Claude (com.anthropic.claude) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening Claude or asking the user to do it manually.
---

# Claude

- **package**: `com.anthropic.claude`
- **category**: ai
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: claude://, claude-hub-permission://, claude-question-reply://, plaid://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.anthropic.claude")
appmap_call(package="com.anthropic.claude", function="<id>", parameters='{"query":"..."}')
appmap_open(target="claude://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **send_prompt** - Send a prompt _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
