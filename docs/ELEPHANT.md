# ELEPHANT — AppMap (sellable product)
updated 2026-12-09 · keeper Zafiro

## PRODUCT (working, on this phone)
- MCP server: python3 /sdcard/Download/appmap_mcp.py → http://127.0.0.1:8798/
  tools: appmap_summary, appmap_functions, appmap_find, appmap_call, appmap_schemes
  auth: X-Api-Key or ?key= = /sdcard/Download/.appmap_token
  supervision: respawn loop `while :; do python3 ...; sleep 2; done` (setsid nohup)
- Executor: nc -L 127.0.0.1:8797 → zfexec.sh (token) → sh as uid 2000; restarted by
  /data/local/tmp/agent/zafiro-stack.sh each loop.
- In-app tool: py_appmap (same 2 layers, TCP first, file-drop fallback)
- Skill: files/skills/app-map/SKILL.md · page: files/appmap/index.html

## MEASURED (2026-12-09, re-measure before quoting)
- MCP transport 37 ms · listMyPolicies 282 ms (15 records) · getUpcomingRenewals 243 ms
- summary 445 ms · find 545 ms · registry 473 KB / 82 fn / 14 apps (cache 1 h)
- file-drop fallback ~450 ms (vs 37-72 ms TCP)

## PROVEN FACTS
- com.policybazaar exposes 8 functions; real customer data returned with no GUI.
- 15 policies incl. Vehicle A ₹11,41,910, Oriental, expires 2027-10-23.
- Empty array was a DEFAULT-PARAMETER result (withinDays=0), not logout. Rule implemented.

## TWO LANES (v1.1, verified)
- Typed: appmap_call -> 14 apps / 82 functions, 160-430 ms
- Universal: appmap_open / appmap_screen / appmap_tap / appmap_type / appmap_key
  -> every app that renders. Measured on WhatsApp (0 functions):
     open 234 ms (am start via resolve-activity), screen 2.5-4.2 s (uiautomator dump, 85 elements),
     tap 114 ms, type 223 ms, key 172 ms.
- MCP surface: 10 tools on 127.0.0.1:8798, token auth, self-respawning wrapper.

## OPEN
1. coverage: 155 third-party apps publish no functions → intent index build
2. public ingress for buyers (tunnel/Cloudflare) + per-tenant tokens
3. billing + quota metering on /tools/call
4. drift detector: alert when a function id changes after an app update

## PUBLISHER SDK (the product, v1)
- /sdcard/Download/appmap-sdk/appmap.manifest.json  (declares app + actions: params, returns, read_only, sla_ms)
- /sdcard/Download/appmap-sdk/verify.py             (live gate: shape + latency + empty-payload + approval rule)
- Listing requires verify.py exit 0. Measured: PolicyBazaar LISTED, 345 ms / 184 ms.
- Dev portal page: files/appmap/dev.html
- Moat = the gate + index + drift detection, not the transport.
