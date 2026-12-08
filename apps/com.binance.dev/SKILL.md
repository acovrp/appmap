---
name: app-dev
description: Drive Binance (com.binance.dev) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Binance or asking the user to do it manually.
---

# Binance

- **package**: `com.binance.dev`
- **category**: investing
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: binance://, bnc://, tc://, wc://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.binance.dev")
appmap_call(package="com.binance.dev", function="<id>", parameters='{"query":"..."}')
appmap_open(target="binance://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_portfolio** - Portfolio
- **list_positions** - Positions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
