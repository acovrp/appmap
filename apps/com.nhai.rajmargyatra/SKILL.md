---
name: app-rajmargyatra
description: Drive RajmargYatra (com.nhai.rajmargyatra) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening RajmargYatra or asking the user to do it manually.
---

# RajmargYatra

- **package**: `com.nhai.rajmargyatra`
- **category**: govt
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: fb445733027733821://, fbconnect://, genericidp://, razorpay://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.nhai.rajmargyatra")
appmap_call(package="com.nhai.rajmargyatra", function="<id>", parameters='{"query":"..."}')
appmap_open(target="fbconnect://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
