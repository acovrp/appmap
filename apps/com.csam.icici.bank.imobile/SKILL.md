---
name: app-imobile
description: Drive ICICI iMobile (com.csam.icici.bank.imobile) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening ICICI iMobile or asking the user to do it manually.
---

# ICICI iMobile

- **package**: `com.csam.icici.bank.imobile`
- **category**: banking
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, nb://, recaptcha://, rib://, upi://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.csam.icici.bank.imobile")
appmap_call(package="com.csam.icici.bank.imobile", function="<id>", parameters='{"query":"..."}')
appmap_open(target="genericidp://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_balance** - Balance
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
