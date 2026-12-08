---
name: app-nobrokerhood
description: Drive NoBrokerHood (com.app.nobrokerhood) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening NoBrokerHood or asking the user to do it manually.
---

# NoBrokerHood

- **package**: `com.app.nobrokerhood`
- **category**: realestate
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: com.app.nobrokerhood://, genericidp://, nobrokerhood://, razorpay://, recaptcha://, tagmanager.c.com.app.nobrokerhood://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.app.nobrokerhood")
appmap_call(package="com.app.nobrokerhood", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.app.nobrokerhood://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_listings** - Search listings

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
