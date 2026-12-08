---
name: app-music
description: Drive Spotify (com.spotify.music) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Spotify or asking the user to do it manually.
---

# Spotify

- **package**: `com.spotify.music`
- **category**: media
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fbconnect://, spotify://, spotify-aa://, spotify-auth-music://, spotify-checkout://, spotify-parental-consent://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.spotify.music")
appmap_call(package="com.spotify.music", function="<id>", parameters='{"query":"..."}')
appmap_open(target="spotify://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_media** - Search
- **get_recent** - Recently played

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
