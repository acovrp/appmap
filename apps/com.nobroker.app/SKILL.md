---
name: app-app
description: Drive NoBroker (com.nobroker.app) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening NoBroker or asking the user to do it manually.
---

# NoBroker

- **package**: `com.nobroker.app`
- **category**: realestate
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: com.nobroker.app://, fbconnect://, genericidp://, io.rzp://, moengage://, nobroker://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.nobroker.app")
appmap_call(package="com.nobroker.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.nobroker.app://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_listings** - Search listings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
