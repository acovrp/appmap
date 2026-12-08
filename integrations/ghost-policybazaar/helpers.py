"""policybazaar helpers - Android 16+ AppFunctions, over adb shell.

These are not UI automations: the app exposes typed functions in the OS registry and we
execute them. That is why there are no taps, screenshots or popup detectors here.
"""
from __future__ import annotations
import json

PKG = "com.policybazaar"
SVC = "expo.modules.appactions.PolicybazaarAppFunctions"


def _call(device, fn: str, params: dict, timeout_s: int = 25) -> dict:
    out = device.adb(
        "shell", "cmd", "app_function", "execute-app-function",
        "--package", PKG,
        "--function", f"{SVC}#{fn}",
        "--parameters", json.dumps(params),
        "--timeout-duration", str(timeout_s),
        timeout=timeout_s + 15,
    )
    body = out[out.index("{"):] if "{" in out else "{}"
    return json.loads(body)


def _rows(resp: dict) -> list[dict]:
    val = resp.get("androidAppfunctionsReturnValue") or []
    return [_flat(r) for r in val]


def _flat(o):
    """AppFunctions wraps every field in a single-item list; unwrap that."""
    if isinstance(o, dict):
        return {k: _flat(v) for k, v in o.items()}
    if isinstance(o, list):
        inner = [_flat(x) for x in o]
        if len(inner) == 1 and not isinstance(inner[0], (dict, list)):
            return inner[0]
        return inner
    return o


def list_policies(device, include_expired: bool = True) -> dict:
    resp = _call(device, "listMyPolicies", {"includeExpired": bool(include_expired)})
    rows = _rows(resp)
    return {"count": len(rows), "policies": rows}


def upcoming_renewals(device, within_days: int = 30) -> dict:
    resp = _call(device, "getUpcomingRenewals", {"withinDays": int(within_days)})
    rows = _rows(resp)
    return {"within_days": within_days, "count": len(rows), "policies": rows}


def open_policy(device, policy_id: str) -> dict:
    resp = _call(device, "openPolicy", {"policyId": str(policy_id)})
    return {"opened": True, "policy_id": policy_id, "raw": resp}


def policies_ok(result) -> bool:
    return isinstance(result, dict) and "count" in result


def renewals_ok(result) -> bool:
    return isinstance(result, dict) and "within_days" in result
