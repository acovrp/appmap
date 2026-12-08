---
name: app-app
description: Drive NAMO (namo.social.app) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening NAMO or asking the user to do it manually.
---

# NAMO

- **package**: `namo.social.app`
- **category**: knowledge
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="namo.social.app")
appmap_call(package="namo.social.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="namo.social.app")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_daily** - Daily item

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
