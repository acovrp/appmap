---
name: app-android
description: Drive Android (com.furlenco.android) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Android or asking the user to do it manually.
---

# Android

- **package**: `com.furlenco.android`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: furlenco://, juspay://, moengage://, razorpay://, singular://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.furlenco.android")
appmap_call(package="com.furlenco.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="furlenco://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
