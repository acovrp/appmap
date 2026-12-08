---
name: app-excel
description: Drive Excel (com.microsoft.office.excel) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Excel or asking the user to do it manually.
---

# Excel

- **package**: `com.microsoft.office.excel`
- **category**: productivity
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: db-sr2l6w70nfb3baf://, ms-excel://, office://, package://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.microsoft.office.excel")
appmap_call(package="com.microsoft.office.excel", function="<id>", parameters='{"query":"..."}')
appmap_open(target="office://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
