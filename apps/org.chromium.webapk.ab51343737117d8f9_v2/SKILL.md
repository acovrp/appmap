---
name: app-ab51343737117d8f9_v2
description: Drive Ab51343737117D8F9_V2 (org.chromium.webapk.ab51343737117d8f9_v2) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Ab51343737117D8F9_V2 or asking the user to do it manually.
---

# Ab51343737117D8F9_V2

- **package**: `org.chromium.webapk.ab51343737117d8f9_v2`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="org.chromium.webapk.ab51343737117d8f9_v2")
appmap_call(package="org.chromium.webapk.ab51343737117d8f9_v2", function="<id>", parameters='{"query":"..."}')
appmap_open(target="org.chromium.webapk.ab51343737117d8f9_v2")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
