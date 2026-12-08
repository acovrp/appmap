---
name: app-southasia
description: Drive OLX (com.olx.southasia) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening OLX or asking the user to do it manually.
---

# OLX

- **package**: `com.olx.southasia`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: olxappin://, olxplutusin://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.olx.southasia")
appmap_call(package="com.olx.southasia", function="<id>", parameters='{"query":"..."}')
appmap_open(target="olxappin://")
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
