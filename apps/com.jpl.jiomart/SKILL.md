---
name: app-jiomart
description: Drive JioMart (com.jpl.jiomart) on this Android phone - ui tier, 3 declared actions, lane appmap_screen. Load before opening JioMart or asking the user to do it manually.
---

# JioMart

- **package**: `com.jpl.jiomart`
- **category**: grocery
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.jpl.jiomart")
appmap_call(package="com.jpl.jiomart", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.jpl.jiomart")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_products** - Search products
- **get_cart** - Cart
- **list_orders** - Orders

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
