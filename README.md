# AppMap

> **Start here:** [`RESEARCH.md`](RESEARCH.md) for the measured facts, [`STATE.md`](STATE.md) for what works and
> what does not, [`SPEC.md`](SPEC.md) for the manifest contract.

## Read this first


**Every app on an Android phone, as a tool an AI agent can call.**

AppMap turns installed apps into typed MCP tools. Two lanes:

| lane | mechanism | coverage | latency |
|---|---|---|---|
| **typed** | Android 16+/17 `AppFunctions` — the app executes the function itself | apps that publish functions | **160–430 ms** |
| **universal** | accessibility tree + input events (`appmap_screen` / `tap` / `type` / `key`) | every app that renders | 0.1–4 s |

Measured on a Pixel 9 / Android 17: MCP round trip **37 ms**, a real third-party action (PolicyBazaar `listMyPolicies`, 15 records) **282 ms**, app launched from cold **234 ms**.

No root. No cloud phone. No MITM. The call runs **inside the app, on the user's own device, with the user's own session** — so bot walls, cert pinning and attestation never enter the picture.

---

## Why this exists

Agent frameworks can read the web, but not your phone. The web has URLs; apps have nothing. AppMap is the missing index:

- what each app can do (**actions**)
- how to call it (**lane**)
- proof it works (**verifier**, not a claim)

It is a **publisher-first** design: app developers declare actions in a manifest, we verify them against a real device, and only then are they listed. Stubs in `index/` are *proposals* awaiting a publisher — nothing there is scraped data or a bypass.

## Quickstart

```bash
# 1. executor: a shell-uid channel (Shizuku/ADB), see executor/
# 2. MCP server
APPMAP_TOKEN_FILE=~/.appmap_token python3 server/appmap_mcp.py     # 127.0.0.1:8798

# 3. any MCP client
curl -s -H "X-Api-Key: $TOKEN" -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' http://127.0.0.1:8798/
```

### Tools

`appmap_summary` · `appmap_functions` · `appmap_find` · `appmap_call` · `appmap_apps` · `appmap_schemes` · `appmap_open` · `appmap_screen` · `appmap_tap` · `appmap_type` · `appmap_key`

## For app developers

```bash
cp sdk/examples/policybazaar.manifest.json myapp.manifest.json   # edit
python3 sdk/verify.py myapp.manifest.json                        # gate
```

The verifier runs every `read_only` action against the live device and fails on: wrong shape, latency above `sla_ms`, empty payloads, or a mutating action without an approval window (`sla_ms >= 1000`).

Real output:

```
verifying PolicyBazaar (com.policybazaar) - 2 actions
  list_my_policies     ok     345 ms  returns=1
  upcoming_renewals    ok     184 ms  returns=1
LISTED - all read-only actions passed on live device
```

## Index

`index/index.json` — 182 apps from a live device, each with brand, category, capability tier and proposed actions. `index/build_registry.py` regenerates it (`cmd package list packages`, `dumpsys package`, launcher resolver).

Current tiers: **typed 14**, **intent 138** (deep link only), **ui 30**.

## Honest limits

- Only apps that publish AppFunctions are **typed**. Today that is 14 of 522 packages; exactly one third-party app has done it.
- The universal lane needs the device **unlocked** and is 20–40× slower than a typed call.
- An empty array is not success — `appmap_call` returns `status:"empty"` with the retry hint, because we hit that bug ourselves (a default `withinDays=0`).
- Stubs are proposals, not integrations. Nothing in this repo reverse-engineers a private API or bypasses an app's security controls.

## License

MIT (see LICENSE). "Android", "AppFunctions" and app names are trademarks of their owners; this repo is not affiliated with them.

## Status values (per app record)

| status | meaning |
|---|---|
| `ok` | vocabulary found (or AppFunctions present) and quality gate passed |
| `thin` | app is installed but exposes little: reason recorded (small vocabulary, webapk, sub-bundle only) |
| `uninstalled` | app was on the device when the index was built, gone at verification |

Coverage is reported against **installed** apps only: `173/173 installed apps verified`, 9 records marked `uninstalled`.
