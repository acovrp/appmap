---
name: app-credit
description: Drive Uni Card (cards.uni.app.credit) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Uni Card or asking the user to do it manually.
---

# Uni Card

- **package**: `cards.uni.app.credit`
- **category**: credit
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fbconnect://, uni://, uniapp://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="cards.uni.app.credit")
appmap_call(package="cards.uni.app.credit", function="<id>", parameters='{"query":"..."}')
appmap_open(target="uni://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **card_summary** - Card summary
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
