---
name: app-api
description: Drive Shizuku (moe.shizuku.privileged.api) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Shizuku or asking the user to do it manually.
---

# Shizuku

- **package**: `moe.shizuku.privileged.api`
- **category**: dev
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="moe.shizuku.privileged.api")
appmap_call(package="moe.shizuku.privileged.api", function="<id>", parameters='{"query":"..."}')
appmap_open(target="moe.shizuku.privileged.api")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_repos** - Repos
- **list_notifications** - Notifications

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
