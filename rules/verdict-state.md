# Verdict state

The Verdict is one state machine. It is in exactly one state, and only `Judged` can say "All clear", so the Verdict never claims a network it hasn't measured. `vectors/verdict-state/*.json` is the authority.

## States

| State | Meaning | Verdict on the network |
|---|---|---|
| `Off` | Diagnostics is off | none, and none on the machine either |
| `Paused` | In a Pause, its Settle Time or Wake Delay included ([`history.md`](history.md), "Pauses") | Ok `Paused` "Resuming measurements" |
| `Offline` | The OS reports no usable network path, or the adapter Diagnostics' `via` names is absent | Crit `Offline` "No network connection", or "{adapter} not connected" |
| `Checking` | The path is up and nothing can be judged yet | Ok `Checking` "Checking the network" |
| `Judged` | The rules decide | the settled Findings ([`verdict.md`](verdict.md)), or "All clear" |

`Paused` and `Checking` are not verdicts on anything: a platform draws them in `surface.text-weak`, never in `severity.ok` or with its mark.

## Input

Each run of the rules gives the machine:

- **`diagnostics_on`**, **`paused`**: as above.
- **`offline`**: the Offline headline, when there is one.
- **`link`**: Diagnostics' Link.
- **`evidence`**: whether a Gateway or Internet member has stats ([`probe-stats.md`](probe-stats.md)) that include a Round started since the latest of: the end of the last Pause, the Link's last change, the path's return. Results from before any of those describe another moment or another network. It is also `true` while the OS reports a captive network (`captive_portal`), which needs no Probe. With no Gateway and no Internet member on it is always `true`: there is nothing to wait for.
- **`firing`**: the rules' Findings.

## Transitions

The first row that matches wins, whatever the state:

| When | To | On entering |
|---|---|---|
| Diagnostics is off | `Off` | Settling is reset |
| `paused` | `Paused` | Settling is reset |
| `offline` is set | `Offline` | every network and DNS rule's run and held Finding is dropped |

Otherwise, from each state:

| From | When | To | On entering |
|---|---|---|---|
| `Off`, `Paused`, `Offline` | always | `Checking` | |
| `Judged`, `Checking` | `link` changed | `Checking` | every network and DNS rule's run and held Finding is dropped |
| `Judged` | no `evidence` | `Checking` | the same |
| `Checking` | `evidence`, and no network or DNS rule fires, or one shows | `Judged` | |

One run can pass through `Checking` to `Judged`.

A rule that fires in `Checking` waits `sustain_s` as it does in `Judged`, and `Checking` goes on until it shows or stops. Total loss right after a resume then reads "Checking the network" and then the fault, never "All clear" in between. Once `Judged`, a rule that starts to fire waits behind "All clear": it may be a blip in a network known to work.

## What shows

- In `Offline`, and in `Checking` without `evidence`, `firing`'s network and DNS Findings are ignored. The Local rules go on in `Offline`, `Checking` and `Judged`.
- The Verdict is the state's own Finding, if it has one, with the showing Findings, sorted as in `verdict.md`; the state's own comes first among equals.
- `Paused` shows its own Finding alone: nothing is measured then.

Before measuring starts, as at launch, the state is `Paused`.

The machine runs when the rules do ([`verdict.md`](verdict.md), "When the rules run"), and at once when a Pause begins or ends, the path or `via` adapter comes or goes, or the Link changes, so what shows never describes a state that has ended.

## Other Links

A platform that shows a state for each other active Link gives one with no stats `Checking`, and any other its rules' own Findings, unsettled.

## Vectors

Each `vectors/verdict-state/*.json` has `sustain_s`, `hold_s` and `steps`, each with `at`, the input and the `expected` `state` and `verdict`. An input left out is `diagnostics_on` `true`, `paused` `false`, `offline` none, `link` as in the step before, `evidence` `false`, `firing` none.
