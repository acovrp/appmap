---
name: app-widget
description: Drive Widget (com.termux.widget) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Widget or asking the user to do it manually.
---

# Widget

- **package**: `com.termux.widget`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.termux.widget")
appmap_call(package="com.termux.widget", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.termux.widget")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
