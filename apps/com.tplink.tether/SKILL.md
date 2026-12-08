---
name: app-tether
description: Drive TP-Link (com.tplink.tether) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening TP-Link or asking the user to do it manually.
---

# TP-Link

- **package**: `com.tplink.tether`
- **category**: iot
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: tplink://, tplinktether://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.tplink.tether")
appmap_call(package="com.tplink.tether", function="<id>", parameters='{"query":"..."}')
appmap_open(target="tplink://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_devices** - Devices

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
