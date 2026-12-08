# Integrations

## ghost-in-the-droid (Ghost in the Droid, MIT, 440★)

Their skill hub format = `skillhub/<login>/<slug>/` with `skill.yaml` (actions, params, steps,
end_state_validator, test_case), `README.md`, `SOFT.md`, optional `bench.yaml`/demo.

`ghost-policybazaar/` is a ready skill: it calls PolicyBazaar's **AppFunctions** over
`adb shell` — zero taps, zero screenshots. First AppFunctions-based skill for that hub.

Live-tested on a Pixel 9 / Android 17: 15 policies, ~280 ms.

Not yet submitted upstream (needs a PR + their CI `ghost skill validate`, which does not build
on Termux because pydantic-core requires Rust).
