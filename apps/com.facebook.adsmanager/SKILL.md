---
name: app-adsmanager
description: Drive FB Ads Manager (com.facebook.adsmanager) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening FB Ads Manager or asking the user to do it manually.
---

# FB Ads Manager

- **package**: `com.facebook.adsmanager`
- **category**: social
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fb-ama://, mwassobloks-reauth://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.facebook.adsmanager")
appmap_call(package="com.facebook.adsmanager", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fb-ama://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_chats** - Chats
- **send_message** - Send message _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
