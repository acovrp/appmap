---
name: app-yesmadamservices
description: Drive YesMadam (yesmadamservices.app.com.yesmadamservices) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening YesMadam or asking the user to do it manually.
---

# YesMadam

- **package**: `yesmadamservices.app.com.yesmadamservices`
- **category**: services
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fbconnect://, mailto://, otpless.bx8liyc01yxpf4obna7o://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="yesmadamservices.app.com.yesmadamservices")
appmap_call(package="yesmadamservices.app.com.yesmadamservices", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fbconnect://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_services** - Search services

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
