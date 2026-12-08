---
name: app-astrosage
description: Drive AstroSage (com.ojassoft.astrosage) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening AstroSage or asking the user to do it manually.
---

# AstroSage

- **package**: `com.ojassoft.astrosage`
- **category**: astrology
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: astrosagekundli://, fb213654749671068://, fbconnect://, genericidp://, link-popup://, razorpay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.ojassoft.astrosage")
appmap_call(package="com.ojassoft.astrosage", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fbconnect://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_horoscope** - Horoscope

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
