---
name: app-mp3
description: Drive Amazon Music (com.amazon.mp3) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Amazon Music or asking the user to do it manually.
---

# Amazon Music

- **package**: `com.amazon.mp3`
- **category**: media
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, amznmp3://, com.amazon.mobile.identity.verification://, wear://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.amazon.mp3")
appmap_call(package="com.amazon.mp3", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_media** - Search
- **get_recent** - Recently played

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
