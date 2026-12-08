---
name: app-bgfa
description: Drive Bhagavad Gita (com.bgfa) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Bhagavad Gita or asking the user to do it manually.
---

# Bhagavad Gita

- **package**: `com.bgfa`
- **category**: knowledge
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: bgfaapp://, fbconnect://, razorpay://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.bgfa")
appmap_call(package="com.bgfa", function="<id>", parameters='{"query":"..."}')
appmap_open(target="bgfaapp://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_daily** - Daily item

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
