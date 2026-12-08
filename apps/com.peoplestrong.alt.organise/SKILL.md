---
name: app-organise
description: Drive PeopleStrong (com.peoplestrong.alt.organise) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening PeopleStrong or asking the user to do it manually.
---

# PeopleStrong

- **package**: `com.peoplestrong.alt.organise`
- **category**: work
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: app://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.peoplestrong.alt.organise")
appmap_call(package="com.peoplestrong.alt.organise", function="<id>", parameters='{"query":"..."}')
appmap_open(target="app://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_items** - List
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
