---
name: app-gallery
description: Drive Box (com.box.gallery) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening Box or asking the user to do it manually.
---

# Box

- **package**: `com.box.gallery`
- **category**: ai
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: REPLACE_WITH_YOUR_REDIRECT_SCHEME_IN_HUGGINGFACE_APP://, com.box.gallery://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="com.box.gallery")
appmap_call(package="com.box.gallery", function="<id>", parameters='{"query":"..."}')
appmap_open(target="com.box.gallery://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **send_prompt** - Send a prompt _(mutating, approval window)_

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
