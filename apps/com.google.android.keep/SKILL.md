---
name: app-keep
description: Drive Keep (com.google.android.keep) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Keep or asking the user to do it manually.
---

# Keep

- **package**: `com.google.android.keep`
- **category**: productivity
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: android-app://, grpc://, messaging-extension://, messaging-extension-install-complete://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.google.android.keep")
appmap_call(package="com.google.android.keep", function="<id>", parameters='{"query":"..."}')
appmap_open(target="grpc://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
