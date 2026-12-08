---
name: app-maadhaarplus
description: Drive mAadhaar (in.gov.uidai.mAadhaarPlus) on this Android phone - intent tier, 1 declared actions, lane appmap_open. Load before opening mAadhaar or asking the user to do it manually.
---

# mAadhaar

- **package**: `in.gov.uidai.mAadhaarPlus`
- **category**: govt
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: genericidp://, maadhaar://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="in.gov.uidai.mAadhaarPlus")
appmap_call(package="in.gov.uidai.mAadhaarPlus", function="<id>", parameters='{"query":"..."}')
appmap_open(target="maadhaar://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **list_documents** - Documents

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
