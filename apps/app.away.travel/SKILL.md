---
name: app-travel
description: Drive Away (app.away.travel) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Away or asking the user to do it manually.
---

# Away

- **package**: `app.away.travel`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: away://, exp+rrnative://, juspay://, juspayexternalapp://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="app.away.travel")
appmap_call(package="app.away.travel", function="<id>", parameters='{"query":"..."}')
appmap_open(target="away://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
