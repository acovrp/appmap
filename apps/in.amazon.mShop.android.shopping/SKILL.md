---
name: app-shopping
description: Drive Amazon (in.amazon.mShop.android.shopping) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Amazon or asking the user to do it manually.
---

# Amazon

- **package**: `in.amazon.mShop.android.shopping`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amazonpay://, apay_deep_intent://, apay_wallet_intent://, bwa_intent://, com.amazon.mobile.identity.verification://, com.amazon.mobile.shopping://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.amazon.mShop.android.shopping")
appmap_call(package="in.amazon.mShop.android.shopping", function="<id>", parameters='{"query":"..."}')
appmap_open(target="in.amazon.mShop.android.shopping://")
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
