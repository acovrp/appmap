---
name: app-sms_telebot
description: Drive Sms_Telebot (com.teslor.sms_telebot) on this Android phone - ui tier, 2 declared actions, lane appmap_screen. Load before opening Sms_Telebot or asking the user to do it manually.
---

# Sms_Telebot

- **package**: `com.teslor.sms_telebot`
- **category**: other
- **tier**: **ui** -> lane `appmap_screen`
- **deep links**: none
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.teslor.sms_telebot")
appmap_call(package="com.teslor.sms_telebot", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.teslor.sms_telebot")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
