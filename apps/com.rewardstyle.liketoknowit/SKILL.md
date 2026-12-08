---
name: app-liketoknowit
description: Drive LTK (com.rewardstyle.liketoknowit) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening LTK or asking the user to do it manually.
---

# LTK

- **package**: `com.rewardstyle.liketoknowit`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: auth0ltk://, com.rewardstyle.liketoknowit://, com.rewardstyle.ltk://, genericidp://, ltk://, ltk-alternate.app.link://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.rewardstyle.liketoknowit")
appmap_call(package="com.rewardstyle.liketoknowit", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.rewardstyle.liketoknowit://")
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
