---
name: app-district
description: Drive Zomato District (com.application.zomato.district) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Zomato District or asking the user to do it manually.
---

# Zomato District

- **package**: `com.application.zomato.district`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, district://, edition://, fb881270617206487://, fbconnect://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.application.zomato.district")
appmap_call(package="com.application.zomato.district", function="<id>", parameters='{"query":"..."}')
appmap_open(target="district://")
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
