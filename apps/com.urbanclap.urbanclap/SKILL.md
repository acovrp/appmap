---
name: app-urbanclap
description: Drive Urban Company (com.urbanclap.urbanclap) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening Urban Company or asking the user to do it manually.
---

# Urban Company

- **package**: `com.urbanclap.urbanclap`
- **category**: services
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, fb1566066270342195://, fbconnect://, juspay://, juspayexternalapp://, urbanclap://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.urbanclap.urbanclap")
appmap_call(package="com.urbanclap.urbanclap", function="<id>", parameters='{"query":"..."}')
appmap_open(target="urbanclap://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_services** - Search services

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
