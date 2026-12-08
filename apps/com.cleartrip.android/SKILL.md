---
name: app-android
description: Drive Cleartrip (com.cleartrip.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Cleartrip or asking the user to do it manually.
---

# Cleartrip

- **package**: `com.cleartrip.android`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: cleartrip://, juspay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.cleartrip.android")
appmap_call(package="com.cleartrip.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="cleartrip://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
