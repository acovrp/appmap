---
name: app-app
description: Drive Vedapath (com.vedapath.app) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Vedapath or asking the user to do it manually.
---

# Vedapath

- **package**: `com.vedapath.app`
- **category**: knowledge
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, razorpay://, recaptcha://, vedapath://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.vedapath.app")
appmap_call(package="com.vedapath.app", function="<id>", parameters='{"query":"..."}')
appmap_open(target="vedapath://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_daily** - Daily item

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
