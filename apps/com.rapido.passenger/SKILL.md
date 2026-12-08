---
name: app-passenger
description: Drive Rapido (com.rapido.passenger) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Rapido or asking the user to do it manually.
---

# Rapido

- **package**: `com.rapido.passenger`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, genericidp://, geo://, juspay://, juspayexternalapp://, rapido://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.rapido.passenger")
appmap_call(package="com.rapido.passenger", function="<id>", parameters='{"query":"..."}')
appmap_open(target="rapido://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
