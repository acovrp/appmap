---
name: app-flowapp
description: Drive Flowapp (com.wispr.flowapp) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Flowapp or asking the user to do it manually.
---

# Flowapp

- **package**: `com.wispr.flowapp`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: flow-app://, wispr-flow://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.wispr.flowapp")
appmap_call(package="com.wispr.flowapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="flow-app://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
