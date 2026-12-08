---
name: app-mobileapp
description: Drive BigBasket (com.bigbasket.mobileapp) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening BigBasket or asking the user to do it manually.
---

# BigBasket

- **package**: `com.bigbasket.mobileapp`
- **category**: grocery
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, bigbasket://, fbconnect://, juspay://, juspayexternalapp://, nudge-4dfacc36ea37a6bbe974673e5d72e1e5://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.bigbasket.mobileapp")
appmap_call(package="com.bigbasket.mobileapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="bigbasket://")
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
