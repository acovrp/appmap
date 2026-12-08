---
name: app-goibibo
description: Drive Goibibo (com.goibibo) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Goibibo or asking the user to do it manually.
---

# Goibibo

- **package**: `com.goibibo`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, fb122023101161980://, fbconnect://, genericidp://, go-mmt://, gobranch://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.goibibo")
appmap_call(package="com.goibibo", function="<id>", parameters='{"query":"..."}')
appmap_open(target="goibibo://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
