---
name: app-translate
description: Drive Translate (com.google.android.apps.translate) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Translate or asking the user to do it manually.
---

# Translate

- **package**: `com.google.android.apps.translate`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: googletranslate://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.apps.translate")
appmap_call(package="com.google.android.apps.translate", function="<id>", parameters='{"query":"..."}')
appmap_open(target="googletranslate://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
