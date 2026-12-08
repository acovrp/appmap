---
name: app-jewellery
description: Drive GIVA (co.giva.jewellery) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening GIVA or asking the user to do it manually.
---

# GIVA

- **package**: `co.giva.jewellery`
- **category**: jewellery
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fbconnect://, givaapp://, juspay://, juspayexternalapp://, razorpay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="co.giva.jewellery")
appmap_call(package="co.giva.jewellery", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fbconnect://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_products** - Search products
- **get_cart** - Cart

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
