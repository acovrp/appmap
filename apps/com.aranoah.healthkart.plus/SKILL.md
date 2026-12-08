---
name: app-plus
description: Drive HealthKart (com.aranoah.healthkart.plus) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening HealthKart or asking the user to do it manually.
---

# HealthKart

- **package**: `com.aranoah.healthkart.plus`
- **category**: health
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: 1mg://, 1mg-web://, amzn://, feature://, genericidp://, juspay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.aranoah.healthkart.plus")
appmap_call(package="com.aranoah.healthkart.plus", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_records** - Records
- **search_products** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
