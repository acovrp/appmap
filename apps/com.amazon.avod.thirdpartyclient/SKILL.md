---
name: app-thirdpartyclient
description: Drive Prime Video (com.amazon.avod.thirdpartyclient) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Prime Video or asking the user to do it manually.
---

# Prime Video

- **package**: `com.amazon.avod.thirdpartyclient`
- **category**: media
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: aiv://, com.amazon.avod.thirdparty://, com.amazon.avod.thirdpartyclient://, intent://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.amazon.avod.thirdpartyclient")
appmap_call(package="com.amazon.avod.thirdpartyclient", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.amazon.avod.thirdparty://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_media** - Search
- **get_recent** - Recently played

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
