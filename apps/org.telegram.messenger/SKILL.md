---
name: app-messenger
description: Drive Telegram (org.telegram.messenger) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Telegram or asking the user to do it manually.
---

# Telegram

- **package**: `org.telegram.messenger`
- **category**: social
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: tc://, tg://, tgb://, ton://, tonsite://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="org.telegram.messenger")
appmap_call(package="org.telegram.messenger", function="<id>", parameters='{"query":"..."}')
appmap_open(target="tc://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_chats** - Chats
- **send_message** - Send message _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
