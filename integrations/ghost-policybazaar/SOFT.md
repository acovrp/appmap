# policybazaar - SOFT skill (LLM-adaptable narrative)

**Package**: `com.policybazaar` (Android 16+ AppFunctions)
**Verified**: 2026-12-09 on a Pixel 9, Android 17 (API 37)
**Skill class**: HARD. Requires the user to be signed in; no checkpoints mid-flow.

## Why there is no UI map here

Every other PolicyBazaar-like skill in this hub would describe screens: Policies tab, list rows,
detail page. That is the fallback, not the method. On Android 16+ this app advertises:

```
expo.modules.appactions.PolicybazaarAppFunctions#listMyPolicies
expo.modules.appactions.PolicybazaarAppFunctions#getUpcomingRenewals
expo.modules.appactions.PolicybazaarAppFunctions#openPolicy
expo.modules.appactions.PolicybazaarAppFunctions#openClaimAssistance
expo.modules.appactions.PolicybazaarAppFunctions#startInsuranceQuote
expo.modules.appactions.PolicybazaarAppFunctions#talkToAdvisor
expo.modules.appactions.PolicybazaarAppFunctions#listMyPolicies ...
```

Discover them on any device with:

```bash
adb shell cmd app_function list-app-functions | grep -A2 policybazaar
```

## Failure modes seen in the field

- **Empty array is not success.** `getUpcomingRenewals` with default parameters returns `[]`
  even for a user with policies (default `withinDays=0`). Always pass explicit parameters
  before concluding "no data".
- The function id is long (`...PolicybazaarAppFunctions#listMyPolicies`); the short name
  `listMyPolicies` alone is rejected.
- If the app is not signed in the call raises `AppFunctionException code 1500` — surface that
  to the user instead of retrying.

## Recognition

`policies_ok` / `renewals_ok` check the returned dict shape (`count`, `policies`), not pixels.
