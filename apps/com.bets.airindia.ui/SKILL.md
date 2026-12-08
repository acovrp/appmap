---
name: app-ui
description: Drive Air India (com.bets.airindia.ui) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Air India or asking the user to do it manually.
---

# Air India

- **package**: `com.bets.airindia.ui`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: airindia://, juspay://, juspayexternalapp://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.bets.airindia.ui")
appmap_call(package="com.bets.airindia.ui", function="<id>", parameters='{"query":"..."}')
appmap_open(target="airindia://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
