---
name: app-torbrowser
description: Drive Tor Browser (org.torproject.torbrowser) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Tor Browser or asking the user to do it manually.
---

# Tor Browser

- **package**: `org.torproject.torbrowser`
- **category**: utility
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: torbrowser://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="org.torproject.torbrowser")
appmap_call(package="org.torproject.torbrowser", function="<id>", parameters='{"query":"..."}')
appmap_open(target="torbrowser://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
