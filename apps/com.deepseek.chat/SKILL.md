---
name: app-chat
description: Drive DeepSeek (com.deepseek.chat) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening DeepSeek or asking the user to do it manually.
---

# DeepSeek

- **package**: `com.deepseek.chat`
- **category**: ai
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: com.deepseek.chat://, dpsk://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.deepseek.chat")
appmap_call(package="com.deepseek.chat", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.deepseek.chat://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **send_prompt** - Send a prompt _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
