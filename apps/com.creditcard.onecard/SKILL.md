---
name: app-onecard
description: Drive OneCard (com.creditcard.onecard) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening OneCard or asking the user to do it manually.
---

# OneCard

- **package**: `com.creditcard.onecard`
- **category**: credit
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, juspay://, juspayexternalapp://, onecard://, recaptcha://, upi://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.creditcard.onecard")
appmap_call(package="com.creditcard.onecard", function="<id>", parameters='{"query":"..."}')
appmap_open(target="onecard://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **card_summary** - Card summary
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
