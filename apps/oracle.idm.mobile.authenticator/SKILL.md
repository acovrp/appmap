---
name: app-authenticator
description: Drive Oracle Auth (oracle.idm.mobile.authenticator) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening Oracle Auth or asking the user to do it manually.
---

# Oracle Auth

- **package**: `oracle.idm.mobile.authenticator`
- **category**: security
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: oma://, oracleauthenticator://, oraclemobileauthenticator://, otpauth://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="oracle.idm.mobile.authenticator")
appmap_call(package="oracle.idm.mobile.authenticator", function="<id>", parameters='{"query":"..."}')
appmap_open(target="oma://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_codes** - List codes

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
