# STATE - where this stopped

## Working, verified on device

1. **MCP server** `server/appmap_mcp.py` on `127.0.0.1:8798` — 11 tools: `appmap_summary`, `appmap_functions`,
   `appmap_find`, `appmap_call`, `appmap_apps`, `appmap_schemes`, `appmap_open`, `appmap_screen`, `appmap_tap`,
   `appmap_type`, `appmap_key`. Token auth (`X-Api-Key`), self-respawning wrapper, reachable over the tailnet.
2. **Executor** `executor/zfexec.sh` — token-gated shell channel on `127.0.0.1:8797`, uid 2000, 65-130 ms.
3. **Publisher gate** `sdk/verify.py` — live shape + latency + empty-payload + approval-window checks.
   PolicyBazaar manifest: **LISTED**, 345 ms / 184 ms.
4. **Index** `index/index.json` + `apps/<pkg>/` — 182 apps with tier, category, deep links, per-app SKILL.md + manifest.
5. **Master map** `index/appmap.master.json` — 173 installed, 164 ok, 9 thin, 1,584 API actions, provenance per app.
6. **Code reader** `tools/code_reader_fast.py` (2.4 s/app) + `tools/oneshot.py` (full sweep, resumable).
7. **Adapters** engine in the MCP server + one recorded adapter (`adapters/com.zeptoconsumerapp.json`) that runs
   **entirely on a hidden virtual display** with tesseract OCR; the user's screen is never touched.
8. **Ghost skill** `integrations/ghost-policybazaar/` — passes `ghost skill validate` (schema v2) and `ghost skill test`.

## Not solved (with the reason)

- **168 apps still need the GUI lane.** They publish no AppFunctions and 75/76 carry attestation, so credentials
  alone cannot drive them. Options are publisher adoption, or per-app repack (breaks integrity), or root (wipes).
- **Root/ROM route rejected for now**: device wipe + `MEETS_STRONG_INTEGRITY` unattainable → banking/GPay break.
- **Public ingress**: the MCP is tailnet-only. No Cloudflare path, no per-tenant keys, no billing/metering.
- **Drift detection**: no watcher yet for "app update changed the vocabulary".
- **OCR price parsing**: the `₹` glyph reads as `2` (246 = ��46). Needs a price-band crop + digit whitelist.
- **9 thin apps**: Teams ships its strings in a sub-bundle; webapk apps genuinely have almost no vocabulary.

## Open questions for whoever picks this up

1. Do we sell the index (adoption-driven, slow) or the OS layer (6 months, breaks banking)?
2. Is a device-owner/MDM deployment (zero-touch accessibility on managed fleets) a viable middle path?
3. Who maintains 168 adapters when apps redesign? That cost is the real product, not the transport.
