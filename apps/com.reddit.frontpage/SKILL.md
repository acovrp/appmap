---
name: app-frontpage
description: Drive Reddit (com.reddit.frontpage) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Reddit or asking the user to do it manually.
---

# Reddit

- **package**: `com.reddit.frontpage`
- **category**: social
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: reddit://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.reddit.frontpage")
appmap_call(package="com.reddit.frontpage", function="<id>", parameters='{"query":"..."}')
appmap_open(target="reddit://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_chats** - Chats
- **send_message** - Send message _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
