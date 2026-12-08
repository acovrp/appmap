---
name: app-app
description: Drive Upstox (in.upstox.app) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Upstox or asking the user to do it manually.
---

# Upstox

- **package**: `in.upstox.app`
- **category**: investing
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: moengage://, plotline-a1048://, upstox://, upstoxpay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.upstox.app")
appmap_call(package="in.upstox.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="upstox://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_portfolio** - Portfolio
- **list_positions** - Positions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
