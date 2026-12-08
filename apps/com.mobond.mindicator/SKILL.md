---
name: app-mindicator
description: Drive Mindicator (com.mobond.mindicator) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Mindicator or asking the user to do it manually.
---

# Mindicator

- **package**: `com.mobond.mindicator`
- **category**: health
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, mobond://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.mobond.mindicator")
appmap_call(package="com.mobond.mindicator", function="<id>", parameters='{"query":"..."}')
appmap_open(target="mobond://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_records** - Records
- **search_products** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
