---
name: app-outlook
description: Drive Outlook (com.microsoft.office.outlook) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Outlook or asking the user to do it manually.
---

# Outlook

- **package**: `com.microsoft.office.outlook`
- **category**: productivity
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: mailto://, ms-outlook://, mscal://, outlook-auth-mos://, outlook-oauth://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.microsoft.office.outlook")
appmap_call(package="com.microsoft.office.outlook", function="<id>", parameters='{"query":"..."}')
appmap_open(target="mailto://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
