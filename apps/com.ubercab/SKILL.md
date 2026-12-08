---
name: app-ubercab
description: Drive Uber (com.ubercab) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Uber or asking the user to do it manually.
---

# Uber

- **package**: `com.ubercab`
- **category**: travel
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: adyen3ds2://, braintree-paypal-connect-fallback.com.ubercab://, braintree-paypal-connect.com.ubercab://, braintree-venmo-connect.com.ubercab://, com.ubercab://, com.ubercab.payment.provider.callback://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.ubercab")
appmap_call(package="com.ubercab", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.ubercab://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_trips** - Search
- **list_bookings** - My bookings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
