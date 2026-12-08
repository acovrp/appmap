---
name: app-app
description: Drive PhonePe (com.phonepe.app) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening PhonePe or asking the user to do it manually.
---

# PhonePe

- **package**: `com.phonepe.app`
- **category**: payments
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: bbps://, bharatconnect://, juspay://, phonepe://, ppe://, upi://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.phonepe.app")
appmap_call(package="com.phonepe.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="phonepe://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_balance** - Balance
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
