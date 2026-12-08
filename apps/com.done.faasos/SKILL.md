---
name: app-faasos
description: Drive Faasos (com.done.faasos) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Faasos or asking the user to do it manually.
---

# Faasos

- **package**: `com.done.faasos`
- **category**: food
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, eatsure://, juspay://, juspayexternalapp://, mailto://, moengage://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.done.faasos")
appmap_call(package="com.done.faasos", function="<id>", parameters='{"query":"..."}')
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
