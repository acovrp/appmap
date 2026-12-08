---
name: app-android
description: Drive Airbnb (com.airbnb.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Airbnb or asking the user to do it manually.
---

# Airbnb

- **package**: `com.airbnb.android`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: airbnb://, com.airbnb.android://, com.airbnb.android.braintree://, com.airbnb.android.braintree.checkout.add.paypal://, com.airbnb.android.braintree.paymentoptions://, com.airbnb.android.development://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.airbnb.android")
appmap_call(package="com.airbnb.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="airbnb://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
