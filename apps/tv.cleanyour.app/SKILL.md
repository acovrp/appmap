---
name: app-app
description: Drive App (tv.cleanyour.app) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening App or asking the user to do it manually.
---

# App

- **package**: `tv.cleanyour.app`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="tv.cleanyour.app")
appmap_call(package="tv.cleanyour.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="tv.cleanyour.app")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
