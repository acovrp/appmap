---
name: app-org
description: Drive DigiYatra (org.digiyatra.org) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening DigiYatra or asking the user to do it manually.
---

# DigiYatra

- **package**: `org.digiyatra.org`
- **category**: govt
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: dyprod://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="org.digiyatra.org")
appmap_call(package="org.digiyatra.org", function="<id>", parameters='{"query":"..."}')
appmap_open(target="dyprod://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
