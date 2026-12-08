---
name: app-android
description: Drive Zeta (in.zeta.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Zeta or asking the user to do it manually.
---

# Zeta

- **package**: `in.zeta.android`
- **category**: finance
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, recaptcha://, zeta://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.zeta.android")
appmap_call(package="in.zeta.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="zeta://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_summary** - Summary
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
