---
name: app-login
description: Drive Login (naukriApp.appModules.login) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Login or asking the user to do it manually.
---

# Login

- **package**: `naukriApp.appModules.login`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: diversityhttps://, fbconnect://, naukri-widgets://, naukri-widgets://promojob.com?code=assessmentBtmSheet://, naukri-widgets://promojob.com?code=promoBtmSheet://, naukri-widgets://widgetcommunity.com?code=CHATBOT_SHEET://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="naukriApp.appModules.login")
appmap_call(package="naukriApp.appModules.login", function="<id>", parameters='{"query":"..."}')
appmap_open(target="diversityhttps://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
