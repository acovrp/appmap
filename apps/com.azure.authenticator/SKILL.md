---
name: app-authenticator
description: Drive MS Authenticator (com.azure.authenticator) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening MS Authenticator or asking the user to do it manually.
---

# MS Authenticator

- **package**: `com.azure.authenticator`
- **category**: security
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: authapp://, microsoft-authenticator://, ms-msa://, msauth://, mspasskey://, openid://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.azure.authenticator")
appmap_call(package="com.azure.authenticator", function="<id>", parameters='{"query":"..."}')
appmap_open(target="authapp://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_codes** - List codes

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
