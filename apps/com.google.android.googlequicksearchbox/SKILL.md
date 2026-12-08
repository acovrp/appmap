---
name: app-googlequicksearchbox
description: Drive Googlequicksearchbox (com.google.android.googlequicksearchbox) on this Android phone - typed tier, 2 declared actions, lane appmap_call. Load before opening Googlequicksearchbox or asking the user to do it manually.
---

# Googlequicksearchbox

- **package**: `com.google.android.googlequicksearchbox`
- **category**: other
- **tier**: **typed** -> lane `appmap_call`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.googlequicksearchbox")
appmap_call(package="com.google.android.googlequicksearchbox", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.google.android.googlequicksearchbox")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
