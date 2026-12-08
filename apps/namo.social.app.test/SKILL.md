---
name: app-test
description: Drive Test (namo.social.app.test) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Test or asking the user to do it manually.
---

# Test

- **package**: `namo.social.app.test`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="namo.social.app.test")
appmap_call(package="namo.social.app.test", function="<id>", parameters='{"query":"..."}')
appmap_open(target="namo.social.app.test")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
