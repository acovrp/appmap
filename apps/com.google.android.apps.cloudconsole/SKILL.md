---
name: app-cloudconsole
description: Drive Cloudconsole (com.google.android.apps.cloudconsole) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Cloudconsole or asking the user to do it manually.
---

# Cloudconsole

- **package**: `com.google.android.apps.cloudconsole`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.apps.cloudconsole")
appmap_call(package="com.google.android.apps.cloudconsole", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.google.android.apps.cloudconsole")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
