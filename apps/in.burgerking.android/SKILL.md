---
name: app-android
description: Drive Burger King (in.burgerking.android) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Burger King or asking the user to do it manually.
---

# Burger King

- **package**: `in.burgerking.android`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, burgerking://, fb123456789012345://, fbconnect://, genericidp://, juspay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.burgerking.android")
appmap_call(package="in.burgerking.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="burgerking://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_restaurants** - Search restaurants
- **list_orders** - Orders
- **get_menu** - Menu

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
