---
name: app-mcdelivery
description: Drive McDonald's (com.il.mcdelivery) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening McDonald's or asking the user to do it manually.
---

# McDonald's

- **package**: `com.il.mcdelivery`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, fbconnect://, juspay://, juspayexternalapp://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.il.mcdelivery")
appmap_call(package="com.il.mcdelivery", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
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
