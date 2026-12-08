---
name: app-customerapp
description: Drive Porter (com.theporter.android.customerapp) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Porter or asking the user to do it manually.
---

# Porter

- **package**: `com.theporter.android.customerapp`
- **category**: logistics
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: apxor://, com.theporter.android.customerapp.apxor://, fbconnect://, genericidp://, geo://, juspay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.theporter.android.customerapp")
appmap_call(package="com.theporter.android.customerapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="apxor://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **track_shipment** - Track _(mutating, approval window)_
- **list_orders** - Orders

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
