---
name: app-palmonas
description: Drive Palmonas (com.palmonas) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Palmonas or asking the user to do it manually.
---

# Palmonas

- **package**: `com.palmonas`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: palmonas://, we-inspector://, we-inspector.com.palmonas://, webengage-inspector://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.palmonas")
appmap_call(package="com.palmonas", function="<id>", parameters='{"query":"..."}')
appmap_open(target="palmonas://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
