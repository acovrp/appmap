---
name: app-tatacliq
description: Drive Tata CLiQ (com.tul.tatacliq) on this Android phone - intent tier, 3 declared actions, lane appmap_open. Load before opening Tata CLiQ or asking the user to do it manually.
---

# Tata CLiQ

- **package**: `com.tul.tatacliq`
- **category**: commerce
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: amzn://, com.tata.tatacliq://, comtatacliq://, comtultatacliq://, comtultatacliqaf://, fb484004418446735://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.tul.tatacliq")
appmap_call(package="com.tul.tatacliq", function="<id>", parameters='{"query":"..."}')
appmap_open(target="amzn://")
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
