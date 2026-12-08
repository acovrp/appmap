---
name: app-kite3
description: Drive Zerodha Kite (com.zerodha.kite3) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Zerodha Kite or asking the user to do it manually.
---

# Zerodha Kite

- **package**: `com.zerodha.kite3`
- **category**: investing
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: kite://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.zerodha.kite3")
appmap_call(package="com.zerodha.kite3", function="<id>", parameters='{"query":"..."}')
appmap_open(target="kite://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_portfolio** - Portfolio
- **list_positions** - Positions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
