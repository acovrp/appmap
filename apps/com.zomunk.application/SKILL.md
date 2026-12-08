---
name: app-application
description: Drive Application (com.zomunk.application) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Application or asking the user to do it manually.
---

# Application

- **package**: `com.zomunk.application`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: exp+zomunk://, fb2129313997243586://, fbconnect://, link-popup://, stripe://, stripe-auth://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.zomunk.application")
appmap_call(package="com.zomunk.application", function="<id>", parameters='{"query":"..."}')
appmap_open(target="zomunk://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
