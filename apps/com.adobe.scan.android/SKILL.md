---
name: app-android
description: Drive Adobe Scan (com.adobe.scan.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Adobe Scan or asking the user to do it manually.
---

# Adobe Scan

- **package**: `com.adobe.scan.android`
- **category**: productivity
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: adobescan://, com.adobe.scan.android://, fbconnect://, readermobile://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.adobe.scan.android")
appmap_call(package="com.adobe.scan.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.adobe.scan.android://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
