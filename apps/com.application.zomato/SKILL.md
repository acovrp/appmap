---
name: app-zomato
description: Drive Zomato (com.application.zomato) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Zomato or asking the user to do it manually.
---

# Zomato

- **package**: `com.application.zomato`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, com.application.zomato://, fbconnect://, geo://, zomato://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.application.zomato")
appmap_call(package="com.application.zomato", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.application.zomato://")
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
