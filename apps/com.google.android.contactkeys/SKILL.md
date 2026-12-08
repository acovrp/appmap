---
name: app-contactkeys
description: Drive Contactkeys (com.google.android.contactkeys) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Contactkeys or asking the user to do it manually.
---

# Contactkeys

- **package**: `com.google.android.contactkeys`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: CONTACTKEYS://, contactkeys://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.contactkeys")
appmap_call(package="com.google.android.contactkeys", function="<id>", parameters='{"query":"..."}')
appmap_open(target="CONTACTKEYS://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
