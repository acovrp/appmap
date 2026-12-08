# Control PolicyBazaar on Android with an AI agent (no taps)

**Read insurance policies through the app's own typed functions.** Android 16+ apps can publish
*AppFunctions* in the OS registry; PolicyBazaar publishes eight. This skill executes them over
`adb shell`, so an agent never opens the UI, never screenshots and never replays a login.

| Action | What it does | Params |
|---|---|---|
| `list_policies` | Every policy the signed-in user holds, active and expired | `include_expired` (default true) |
| `upcoming_renewals` | Policies renewing within N days | `within_days` (default 30) |
| `open_policy` | Deep-opens one policy's screen (navigation only) | `policy_id` |

Why this matters: PolicyBazaar's own service mints the answer. There is no scraping, no
anti-bot bypass, no credential handling — the app answers its user.

## Measured

- `listMyPolicies` on a Pixel 9 (Android 17): **~280 ms**, 15 policies, structured JSON
- `getUpcomingRenewals`: **~240 ms**
- Zero taps, zero screenshots

## Requirements

- Android **16+** (AppFunctions registry), PolicyBazaar installed and signed in.
- The user must already be logged in once; the skill deliberately does not log anyone in.
- Read functions only; nothing here changes a policy or pays anything.

## Install

```bash
ghost skill install acovrp/policybazaar
```

## Data access

Reads insurance policy data (vehicle/model, insurer, cover amount, dates). It stays on the
device; the skill only returns what the app returns.
