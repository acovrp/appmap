---
name: app-androidapp
description: Drive CRED (com.dreamplug.androidapp) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening CRED or asking the user to do it manually.
---

# CRED

- **package**: `com.dreamplug.androidapp`
- **category**: finance
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: cred://, credaccess://, credpay://, genericidp://, juspay://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.dreamplug.androidapp")
appmap_call(package="com.dreamplug.androidapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="cred://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_summary** - Summary
- **list_transactions** - Transactions

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
