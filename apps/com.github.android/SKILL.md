---
name: app-android
description: Drive GitHub (com.github.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening GitHub or asking the user to do it manually.
---

# GitHub

- **package**: `com.github.android`
- **category**: dev
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: github://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.github.android")
appmap_call(package="com.github.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="github://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_repos** - Repos
- **list_notifications** - Notifications

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
