# AppMap Manifest v1.0

A manifest declares what one app can do, in a form an agent can call and a verifier can test.

## Shape

```json
{
  "manifestVersion": "1.0",
  "status": "stub | declared | verified",
  "app": { "package": "com.example.app", "name": "Example", "category": "commerce" },
  "capabilities": { "tier": "typed|intent|ui", "lane": "appmap_call|appmap_open|appmap_screen",
                    "deeplinks": ["example"], "main": "com.example.app/.MainActivity" },
  "actions": [ {
      "id": "search_products",
      "title": "Search products",
      "description": "query -> products with price and stock",
      "function": "<AppFunction id or on-device endpoint>",
      "params": { "query": { "type": "string", "required": true } },
      "returns": { "type": "array", "item": { "id": "string", "title": "string", "price": "number" } },
      "read_only": true,
      "sla_ms": 800,
      "pii": false
  } ]
}
```

## Rules a manifest must pass

1. `manifestVersion` = `1.0`; `app.package`, `app.name`, `app.category` present.
2. Every action has `id`, `title`, `function`, `returns`; ids unique.
3. Mutating actions (`read_only: false`) require `sla_ms >= 1000` — a human approval window.
4. Every `read_only` action must return a non-empty payload with explicit parameters when called live.
5. Measured latency must be within `sla_ms`.

`verify.py` enforces all five and exits non-zero otherwise. Listing is a gate, not a formality.

## Tiers

- **typed** — the app implements actions as `AppFunctions` (Android 16+/17). Agent calls them directly; ~160–430 ms; no GUI.
- **intent** — the app exposes a deep link. Agents can open a precise screen; no data.
- **ui** — no functions, no link. The universal accessibility lane drives it.

## Status progression

`stub` (proposed by the index) → `declared` (publisher wrote functions) → `verified` (verifier passed on a live device). Only `verified` actions are advertised to agents.
