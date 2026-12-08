---
name: app-android
description: Drive Myntra (com.myntra.android) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Myntra or asking the user to do it manually.
---

# Myntra

- **package**: `com.myntra.android`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: juspay://, juspayexternalapp://, myntra://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.myntra.android")
appmap_call(package="com.myntra.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="myntra://")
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
