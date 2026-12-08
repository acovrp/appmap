---
name: app-android
description: Drive CaratLane (com.caratlane.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening CaratLane or asking the user to do it manually.
---

# CaratLane

- **package**: `com.caratlane.android`
- **category**: jewellery
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: caratlane://, fb161960993849865://, fbconnect://, genericidp://, juspay://, moengage://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.caratlane.android")
appmap_call(package="com.caratlane.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="caratlane://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_products** - Search products
- **get_cart** - Cart

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
