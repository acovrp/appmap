---
name: app-katana
description: Drive Facebook (com.facebook.katana) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Facebook or asking the user to do it manually.
---

# Facebook

- **package**: `com.facebook.katana`
- **category**: social
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: dialtone://, facebook://, fb://, fbapp://, fbbpf://, fbbpfi://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.facebook.katana")
appmap_call(package="com.facebook.katana", function="<id>", parameters='{"query":"..."}')
appmap_open(target="facebook://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_chats** - Chats
- **send_message** - Send message _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
