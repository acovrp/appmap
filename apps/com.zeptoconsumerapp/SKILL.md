---
name: app-zeptoconsumerapp
description: Drive Zepto (com.zeptoconsumerapp) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Zepto or asking the user to do it manually.
---

# Zepto

- **package**: `com.zeptoconsumerapp`
- **category**: grocery
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, juspay://, juspayexternalapp://, zepto://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.zeptoconsumerapp")
appmap_call(package="com.zeptoconsumerapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="zepto://")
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
