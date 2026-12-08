---
name: app-magazines
description: Drive Magazines (com.google.android.apps.magazines) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Magazines or asking the user to do it manually.
---

# Magazines

- **package**: `com.google.android.apps.magazines`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: currents://, magazines://, newsstand://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.apps.magazines")
appmap_call(package="com.google.android.apps.magazines", function="<id>", parameters='{"query":"..."}')
appmap_open(target="magazines://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
