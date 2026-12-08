---
name: app-companion
description: Drive Companion (com.google.android.apps.wear.companion) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Companion or asking the user to do it manually.
---

# Companion

- **package**: `com.google.android.apps.wear.companion`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: com.google.android.wear.companion://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.apps.wear.companion")
appmap_call(package="com.google.android.apps.wear.companion", function="<id>", parameters='{"query":"..."}')
appmap_open(target="wear://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
