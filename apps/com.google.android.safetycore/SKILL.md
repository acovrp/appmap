---
name: app-safetycore
description: Drive Safetycore (com.google.android.safetycore) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Safetycore or asking the user to do it manually.
---

# Safetycore

- **package**: `com.google.android.safetycore`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: app://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.safetycore")
appmap_call(package="com.google.android.safetycore", function="<id>", parameters='{"query":"..."}')
appmap_open(target="app://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
