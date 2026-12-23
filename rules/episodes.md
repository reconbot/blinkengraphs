# Episodes

An Episode is one rule's stretch in the Verdict: from the first run of the rules it showed to the last, after Settling ([`verdict.md`](verdict.md)). Episodes answer "did something happen while I was away?", so every platform derives them the same way and keeps them. `vectors/episodes/*.json` is the authority.

## Deriving

Each time the rules run, at `at`, take the Verdict shown, each Finding with its rule id:

- A rule that shows and has no open Episode **opens** one: `start` and `end` are `at`, and its `severity` and `headline` are the Finding's.
- A rule that shows and has an open Episode extends it: `end` becomes `at`. A Finding more severe than the Episode's (Crit over Warn) replaces its `severity` and `headline`. One of equal severity changes neither, so the headline is the first at the Episode's worst.
- A rule with an open Episode that doesn't show **closes** it. Showing again later opens a new one.
- A Pause ends every open Episode before the first run after it. A Pause drops every Finding, so one that shows again right after it, such as `offline`, opens a new Episode.

`resuming`, `checking` ([`verdict-state.md`](verdict-state.md)) and All clear open none: none is a fault.

An Episode's `end` is the last run it showed, so one that showed for a single run has `end = start`. `start` and `end` are Unix seconds; the rules' monotonic clock decides only Settling. `open` is true until it closes. A platform also records the Link the Verdict was drawn from at `start`.

## Keeping

A platform keeps a closed Episode as long as History's A3 keeps a day: until `end ≤ now − rows × 86 400`, with A3's Rows kept ([`history.md`](history.md), Archives). An open Episode stays. Episodes reach disk with Raw, so one open at a kill closes at its last `end` on the next launch.

Episodes are listed newest `start` first in a platform's UI. The vectors list them in the order they opened: by `start`, then the Settling id table's order ([`verdict.md`](verdict.md), Settling).

## Vectors

Each `vectors/episodes/*.json` lists `steps`, each with `at`, the `verdict` shown then (each Finding with its `rule` id; All clear has none), and `"after_pause": true` on the first run after a Pause. `expected` is every Episode after the last step, with `rule`, `domain`, `severity`, `headline`, `start`, `end` and `open`.
