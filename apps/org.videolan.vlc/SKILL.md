---
name: app-vlc
description: Drive VLC (org.videolan.vlc) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening VLC or asking the user to do it manually.
---

# VLC

- **package**: `org.videolan.vlc`
- **category**: media
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: ftp://, ftpes://, ftps://, httplive://, icyx://, mms://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="org.videolan.vlc")
appmap_call(package="org.videolan.vlc", function="<id>", parameters='{"query":"..."}')
appmap_open(target="vlc://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_media** - Search
- **get_recent** - Recently played

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
