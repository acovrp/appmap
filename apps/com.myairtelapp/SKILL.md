---
name: app-myairtelapp
description: Drive Airtel (com.myairtelapp) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Airtel or asking the user to do it manually.
---

# Airtel

- **package**: `com.myairtelapp`
- **category**: telecom
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, bbps://, juspay://, moengage://, myairtel://, tagmanager.c.com.myairtelapp://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.myairtelapp")
appmap_call(package="com.myairtelapp", function="<id>", parameters='{"query":"..."}')
appmap_open(target="myairtel://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **get_plan** - Plan
- **get_usage** - Usage

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
