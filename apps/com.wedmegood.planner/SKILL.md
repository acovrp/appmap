---
name: app-planner
description: Drive WedMeGood (com.wedmegood.planner) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening WedMeGood or asking the user to do it manually.
---

# WedMeGood

- **package**: `com.wedmegood.planner`
- **category**: services
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fbconnect://, genericidp://, httpsharable://, razorpay://, recaptcha://, sharesample://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.wedmegood.planner")
appmap_call(package="com.wedmegood.planner", function="<id>", parameters='{"query":"..."}')
appmap_open(target="wedmegood://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_services** - Search services

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
