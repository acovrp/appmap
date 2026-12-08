---
name: app-stella
description: Drive Stella (com.facebook.stella) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Stella or asking the user to do it manually.
---

# Stella

- **package**: `com.facebook.stella`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fb://, fb-viewapp://, meta-ai://, mwa://, stella://, stellaapp://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.facebook.stella")
appmap_call(package="com.facebook.stella", function="<id>", parameters='{"query":"..."}')
appmap_open(target="stella://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
