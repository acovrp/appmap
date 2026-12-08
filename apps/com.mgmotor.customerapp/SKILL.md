---
name: app-customerapp
description: Drive MG Motor (com.mgmotor.customerapp) on this Android phone - ui tier, 1 declared actions, lane appmap_screen. Load before opening MG Motor or asking the user to do it manually.
---

# MG Motor

- **package**: `com.mgmotor.customerapp`
- **category**: auto
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.mgmotor.customerapp")
appmap_call(package="com.mgmotor.customerapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.mgmotor.customerapp")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_vehicle_status** - Vehicle status

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
