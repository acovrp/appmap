---
name: app-bhfl
description: Drive Bajaj Finance (com.bhfl) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Bajaj Finance or asking the user to do it manually.
---

# Bajaj Finance

- **package**: `com.bhfl`
- **category**: banking
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: bajajfinsmt://, genericidp://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.bhfl")
appmap_call(package="com.bhfl", function="<id>", parameters='{"query":"..."}')
appmap_open(target="bajajfinsmt://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_balance** - Balance
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
