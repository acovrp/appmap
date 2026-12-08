---
name: app-mobile
description: Drive Kotak Bank (com.kotak.bank.mobile) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Kotak Bank or asking the user to do it manually.
---

# Kotak Bank

- **package**: `com.kotak.bank.mobile`
- **category**: banking
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: MB2://, kotakapp://, quicklinks://, upi://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.kotak.bank.mobile")
appmap_call(package="com.kotak.bank.mobile", function="<id>", parameters='{"query":"..."}')
appmap_open(target="kotakapp://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_balance** - Balance
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
