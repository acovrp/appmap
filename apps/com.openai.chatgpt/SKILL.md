---
name: app-chatgpt
description: Drive ChatGPT (com.openai.chatgpt) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening ChatGPT or asking the user to do it manually.
---

# ChatGPT

- **package**: `com.openai.chatgpt`
- **category**: ai
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: chatgpt://, com.openai.chat://, com.openai.chatgpt://, link-popup://, plaid://, stripe://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.openai.chatgpt")
appmap_call(package="com.openai.chatgpt", function="<id>", parameters='{"query":"..."}')
appmap_open(target="chatgpt://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **send_prompt** - Send a prompt _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
