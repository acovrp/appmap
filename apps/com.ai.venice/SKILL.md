---
name: app-venice
description: Drive Venice (com.ai.venice) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Venice or asking the user to do it manually.
---

# Venice

- **package**: `com.ai.venice`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: exp+venice-ai://, link-popup://, stripe://, stripe-auth://, stripe-connect://, stripesdk://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.ai.venice")
appmap_call(package="com.ai.venice", function="<id>", parameters='{"query":"..."}')
appmap_open(target="stripe://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
