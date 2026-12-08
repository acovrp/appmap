---
name: app-club
description: Drive Savesage (com.savesage.club) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Savesage or asking the user to do it manually.
---

# Savesage

- **package**: `com.savesage.club`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: com.savesage.club://, fbconnect://, savesage://, savesageapp://, savesagepx://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.savesage.club")
appmap_call(package="com.savesage.club", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.savesage.club://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search_products** - Search products
- **get_cart** - Cart
- **list_orders** - Orders

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
