---
name: app-txtpad
description: Drive TxtPad (vladyslavpohrebniakov.txtpad) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening TxtPad or asking the user to do it manually.
---

# TxtPad

- **package**: `vladyslavpohrebniakov.txtpad`
- **category**: productivity
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="vladyslavpohrebniakov.txtpad")
appmap_call(package="vladyslavpohrebniakov.txtpad", function="<id>", parameters='{"query":"..."}')
appmap_open(target="vladyslavpohrebniakov.txtpad")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents
- **search** - Search

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
