---
name: app-fitbitmobile
description: Drive Fitbit (com.fitbit.FitbitMobile) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Fitbit or asking the user to do it manually.
---

# Fitbit

- **package**: `com.fitbit.FitbitMobile`
- **category**: health
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, fitbit://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.fitbit.FitbitMobile")
appmap_call(package="com.fitbit.FitbitMobile", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fitbit://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_records** - Records
- **search_products** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
