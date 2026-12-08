---
name: app-ezykamp
description: Drive EzyKamp (com.cpplusworld.ezykamp) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening EzyKamp or asking the user to do it manually.
---

# EzyKamp

- **package**: `com.cpplusworld.ezykamp`
- **category**: education
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, cpkamerasmart://, module.entrance://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.cpplusworld.ezykamp")
appmap_call(package="com.cpplusworld.ezykamp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_courses** - Courses

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
