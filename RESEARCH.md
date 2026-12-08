# RESEARCH - measured facts, not claims

Every number here was produced on a Pixel 9 (Android 17 / API 37) between 2026-12-08 and 2026-12-09.
Re-measure before quoting; the device, the apps and the OS all move.

## 1. AppFunctions (the endpoint lane)

- `cmd app_function list-app-functions` exists on Android 17 and returns every typed function an app publishes.
- Count on this device: **82 unique functions across 14 apps**.
- Third-party apps that publish any: **1** (`com.policybazaar`, 8 functions).
- Real execution proven: `com.policybazaar#listMyPolicies` returns **15 policies in ~280 ms**, app never opened.
- `com.android.settings#getBatteryDeviceState` returns structured device state in ~3 s (455 KB payload).
- Empty array is NOT success: `getUpcomingRenewals` with default parameters returns `[]` for a user who has
  policies (default `withinDays=0`). That bug is why `appmap_call` returns `status:"empty"` with a retry hint.

## 2. Attestation census (why credentials alone do not work)

Scanned the code of **76** consumer apps (grocery, food, commerce, travel, finance, banking, payments, credit,
investing, jewellery, social, media, health, insurance) for request-signing / device-attestation SDKs:

| guard | apps |
|---|---|
| PerimeterX (`_px`) | 61 |
| Play Integrity | 58 |
| device fingerprint | 46 |
| reCAPTCHA | 42 |
| Akamai (`_abck`) | 36 |
| SafetyNet | 21 |
| Bouncer (Zepto) | 13 |
| DataDome | 3 |

**75 of 76 guarded.** Only `com.zerodha.kite3` showed no guard marker.
Raw data: `tools/guards.json`, `tools/guard_scan.log`.

Conclusion: credentials prove *who* you are; attestation proves *that the request came from a genuine app
instance*. The token is minted inside the app, with Play Integrity verdicts bound to package + signature.
Replaying from outside fails — measured, not assumed.

## 3. TLS interception feasibility (Zepto, examined)

`res/xml/network_security_config.xml` contains domain-configs for `80.in.safr.sekuramobile.com`,
`api-csp.airtel.in`, `in-vil.ipification.com`, `partnerapi.jio.com` (cleartext permitted for those).

- **No `pin-set`** — Zepto does not certificate-pin.
- **No `trust-anchors`** — so the default applies: **system CAs only**. A user-installed CA is ignored.
- Therefore interception does not fail on pinning, it fails on the CA store: system CA needs root (or a repack).

## 4. The three routes and their price

| route | works on stock Android? | scalable? | price |
|---|---|---|---|
| AppFunctions (publisher ships it) | yes | yes, when adopted | 1 of 173 apps today |
| GUI / accessibility (incl. hidden display + OCR) | yes | per-app recipes | 1-3 s per action, decays on redesign |
| Network interception | no | no | system CA = root, or per-app repack (breaks integrity) |

Root, measured constraints: bootloader is locked (`ro.boot.flash.locked=1`), unlocking wipes the device, and
`MEETS_STRONG_INTEGRITY` is unattainable with an unlocked bootloader (2026 community consensus), which is what
banking/UPI apps that refuse to run check.

## 5. Code reading (getting the source, not the result)

- Regex over a Hermes bundle: useless (byte noise).
- `hbctool`: fails on HBC v96.
- Full `hermes-dec` disassembly: correct but **~180 s/app** and a 145 MB `.hasm`.
- **`HBCReader.read_whole_file()` from hermes_dec: correct and 2.4 s/app (≈70x faster)** — parses the header and
  string table without touching instructions.
- One-shot sweep of all installed apps: **173/173 verified, 0 failures**, 1,584 API action paths across 92 apps.
- Native apps (127 of 173) have no JS bundle; their map stops at DEX-level vocabulary and manifests.

## 6. Prior art (checked on GitHub, 2026-12-09)

| repo | stars | what it already does |
|---|---|---|
| ghost-in-the-droid/android-agent | 440 | 66 MCP tools + 117 skills for 113 apps, MIT |
| Zfinix/another | 919 | Mac → Android mirror + MCP server |
| hridaya423/phonedriver | 474 | screen-as-text phone control |
| droiddesk-cloudphone/android-phone-mcp | 48 | self-hosted, no runtime ADB |

Transport and per-app skills are commodity. What is not: the AppFunctions lane, the publisher verifier, and a map
with provenance + a quality gate. That is the only part worth building here.

## 7. Performance ledger (median, measured)

| operation | ms |
|---|---|
| MCP round trip (localhost JSON-RPC) | 37 |
| exec transport (token-gated shell) | 65-130 (file bridge was ~450) |
| AppFunctions call (PolicyBazaar) | 282 |
| app open | 189-234 |
| screen read via accessibility | 2500-6700 |
| tap / type | 114 / 223 |
| hidden display + OCR read (tesseract 5.5.5, 2x upscale) | 5900 |
