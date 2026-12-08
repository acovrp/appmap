---
name: app-free
description: Drive Free (easy.sudoku.puzzle.solver.free) on this Android phone - intent tier, 2 declared actions, lane appmap_open. Load before opening Free or asking the user to do it manually.
---

# Free

- **package**: `easy.sudoku.puzzle.solver.free`
- **category**: other
- **tier**: **intent** -> lane `appmap_open`
- **deep links**: appmetrica://, fb1293933730743419://, fbconnect://, genericidp://, oakeversudoku://, recaptcha://
- **verified**: no - stub, awaiting publisher

## How an agent uses it

```text
appmap_functions(package="easy.sudoku.puzzle.solver.free")
appmap_call(package="easy.sudoku.puzzle.solver.free", function="<id>", parameters='{"query":"..."}')
appmap_open(target="appmetrica://")
appmap_screen() -> appmap_tap(index=N) -> appmap_type(text="...")
```

## Declared actions

- **search** - Search
- **get_profile** - Profile

## Rules

- Empty result is not success: `appmap_call` returns `status:"empty"` - retry with explicit parameters.
- Mutating actions need `sla_ms >= 1000` and a human confirmation.
- Nothing here bypasses the app's security: the call runs inside the app with the user's own session.
