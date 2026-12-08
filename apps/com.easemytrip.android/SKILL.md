---
name: app-android
description: Drive EaseMyTrip (com.easemytrip.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening EaseMyTrip or asking the user to do it manually.
---

# EaseMyTrip

- **package**: `com.easemytrip.android`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: beckn://, easemytrip://, fbconnect://, genericidp://, moengage://, razorpay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.easemytrip.android")
appmap_call(package="com.easemytrip.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="easemytrip://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
