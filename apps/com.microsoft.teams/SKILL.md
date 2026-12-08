---
name: app-teams
description: Drive Teams (com.microsoft.teams) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Teams or asking the user to do it manually.
---

# Teams

- **package**: `com.microsoft.teams`
- **category**: productivity
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: msauth://, msteams://, msteams-fl://, tel://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.microsoft.teams")
appmap_call(package="com.microsoft.teams", function="<id>", parameters='{"query":"..."}')
appmap_open(target="msauth://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
