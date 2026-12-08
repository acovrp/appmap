---
name: app-makemytrip
description: Drive MakeMyTrip (com.makemytrip) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening MakeMyTrip or asking the user to do it manually.
---

# MakeMyTrip

- **package**: `com.makemytrip`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, fb1216011665646850://, fbconnect://, genericidp://, go-mmt://, juspay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.makemytrip")
appmap_call(package="com.makemytrip", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
