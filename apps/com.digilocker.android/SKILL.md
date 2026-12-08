---
name: app-android
description: Drive DigiLocker (com.digilocker.android) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening DigiLocker or asking the user to do it manually.
---

# DigiLocker

- **package**: `com.digilocker.android`
- **category**: govt
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.digilocker.android")
appmap_call(package="com.digilocker.android", function="<id>", parameters='{"query":"..."}')
appmap_open(target="genericidp://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
