---
name: app-upiapp
description: Drive BHIM UPI (in.org.npci.upiapp) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening BHIM UPI or asking the user to do it manually.
---

# BHIM UPI

- **package**: `in.org.npci.upiapp`
- **category**: payments
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: bbps://, bhim://, moengage://, upi://, upiGlobal://, upiglobal://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.org.npci.upiapp")
appmap_call(package="in.org.npci.upiapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="upi://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_balance** - Balance
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
