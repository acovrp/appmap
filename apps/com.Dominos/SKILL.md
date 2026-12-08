---
name: app-dominos
description: Drive Domino's (com.Dominos) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Domino's or asking the user to do it manually.
---

# Domino's

- **package**: `com.Dominos`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, dominos://, fbconnect://, jbl://, jubilant://, moengage://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.Dominos")
appmap_call(package="com.Dominos", function="<id>", parameters='{"query":"..."}')
appmap_open(target="dominos://")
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
