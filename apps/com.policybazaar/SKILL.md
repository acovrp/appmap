---
name: app-policybazaar
description: Drive PolicyBazaar (com.policybazaar) on this Android phone — typed tier, 2 declared actions, lane appmap_call. Load before opening PolicyBazaar or asking the user to do it manually.
---

# PolicyBazaar

- **package**: `com.policybazaar`
- **category**: insurance
- **tier**: **typed** → lane `appmap_call`
- **deep links**: moengage://, pbapp://
- **verified**: no — stub, awaiting publisher

## How an agent uses it

```text
# 1. what can it do?
appmap_functions(package="com.policybazaar")

# 2. typed lane (no GUI, ~160-430 ms)
appmap_call(package="com.policybazaar", function="<id>", parameters='{"query":"..."}')

# 3. intent lane (open a precise screen, no data)
appmap_open(target="moengage://")

# 4. universal lane (read the screen, then act)
appmap_screen() → appmap_tap(index=N) → appmap_type(text="...")
```

## Declared actions

- **list_policies** — My policies
- **upcoming_renewals** — Renewals

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` — retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
