---
name: app-eta
description: Drive Eta (io.github.mangi.eta) on this Android phone - ui tier, 1 declared actions, lane appmap_screen. Load before opening Eta or asking the user to do it manually.
---

# Eta

- **package**: `io.github.mangi.eta`
- **category**: ai
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="io.github.mangi.eta")
appmap_call(package="io.github.mangi.eta", function="<id>", parameters='{"query":"..."}')
appmap_open(target="io.github.mangi.eta")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **send_prompt** - Send a prompt _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
