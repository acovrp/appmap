---
name: app-rblmycard
description: Drive RBL MyCard (com.rbl.rblmycard) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening RBL MyCard or asking the user to do it manually.
---

# RBL MyCard

- **package**: `com.rbl.rblmycard`
- **category**: credit
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: mycard://, mycarduat://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.rbl.rblmycard")
appmap_call(package="com.rbl.rblmycard", function="<id>", parameters='{"query":"..."}')
appmap_open(target="mycard://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **card_summary** - Card summary
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
