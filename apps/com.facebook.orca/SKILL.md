---
name: app-orca
description: Drive Messenger (com.facebook.orca) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Messenger or asking the user to do it manually.
---

# Messenger

- **package**: `com.facebook.orca`
- **category**: social
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fb-messenger://, fb-messenger-family://, fb-messenger-sametask://, fb-messenger-secure://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.facebook.orca")
appmap_call(package="com.facebook.orca", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fb-messenger://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_chats** - Chats
- **send_message** - Send message _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
