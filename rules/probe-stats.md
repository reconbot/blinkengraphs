# Probe stats

How each platform turns a network Probe's results into the stats the Verdict and the Panel read. `vectors/probe-stats/*.json` is the authority: for each vector's `results`, `now`, `raw_s`, `recent_window_s`, `latency_window_s` and `interval_s`, an implementation conforms when it produces `expected` to within 0.01.

## Results

A network Probe's result ([`probe.md`](probe.md), "Results") is `(at, status, rtt_ms)`, where `at` is its Round's whole Unix second ([`history.md`](history.md), "Rounds"), `status` is `success` or `failure`, and `rtt_ms` is present on a success only. A Round with no answer before the Probe's `timeout_ms` is a failure, as is an error such as a failed TLS handshake.

`rtt_ms` is a whole number of milliseconds: the measured round trip `d`, in milliseconds, recorded as `⌊d + 0.5⌋`. A reply faster than 0.5 ms records 0 and displays as "< 1 ms". Finer resolution tells a user nothing, and whole numbers keep every platform's stored values, ranks and Rows identical. Stats and aggregates computed from them, such as `jitter_ms` or avg, can still have fractions; displays show whole milliseconds. `vectors/rtt/whole-ms.json` covers the rounding.

A Probe that sends nothing records nothing, so it is not a loss: denied by the OS (for example iOS Local Network Privacy blocking the Gateway), a name that doesn't resolve, or a family its Link can't reach. It then has no stats and is absent from the Verdict input; the platform says why outside the Verdict. IPv6 needs IPv6 on the path. IPv4 needs IPv4, native or translated (464XLAT, NAT64): on an IPv6-only path, an IPv4 send that fails at once for lack of a route marks IPv4 unreachable.

While the OS reports no network path, platforms send no Probes and record nothing; the Verdict's state is `Offline` instead ([`verdict-state.md`](verdict-state.md)).

A Probe is sent on a Link only if that Link routes its host. A host the Link doesn't route, such as 1.1.1.1 on a split-tunnel VPN that carries only 10.0.0.0/8, is not sent on it and records nothing.

A Round cut by a Pause records nothing ([`history.md`](history.md), "Pauses").

Stats are per Probe and Link. Raw keeps results for `raw_s` (2 h) ([`history.md`](history.md), "Raw").

## Stats

Let *window* be the results with `at > now − window_s`, where `window_s = max(recent_window_s, 3 × interval_s)`: `defaults.json` `history.recent_window_s` (30), or three of the Probe's Rounds if that is longer, so a slow Probe's loss rests on more than one Round. The window is measured back from now, not from the newest result, so results from before a Pause age out of it. *Replies* are the window's successes, in arrival order.

The *latency window* is measured the same way from `history.latency_window_s` (10): `max(latency_window_s, 3 × interval_s)`. It is shorter so latency follows what is happening now. Loss keeps the longer window, because one lost Round in 10 is already 10%, past the Verdict's 5% line, and one in 30 isn't.

| Stat | Definition |
|---|---|
| `loss` | `failures / window`: the share of Rounds that failed |
| `rtt_ms` | 95th percentile of the replies in the latency window: sorted ascending, the element at index `⌊(n − 1) × 95 / 100⌋`. Absent when it holds no replies |
| `baseline_ms` | 10th percentile of every RTT in Raw (`at > now − raw_s`), not only the window: sorted ascending, the element at index `⌊(n − 1) × 10 / 100⌋`. Absent when there are none |
| `jitter_ms` | Mean absolute difference between consecutive replies. Absent with fewer than two |

A Probe whose window is empty has no stats: it is absent from the Verdict input, and its latency shows "–".

`rtt_ms` is p95 because it shows the slow tail a median hides ([ADR 0012](../docs/adr/0012-latency-is-p95-everywhere.md)). For 2 to 20 replies it is the second highest, so one slow reply doesn't move it and two do.

The baseline spans all of Raw so that congestion lasting most of the window still reads as a rise above normal.

Every percentile here and in [`graph-aggregate.md`](graph-aggregate.md) uses one rank: pX of *n* sorted values is the element at index `⌊(n − 1) × X / 100⌋`, in integer arithmetic. `rtt_ms` is p95 and `baseline_ms` is p10.

## Shown latency

A Probe's card shows one latency for its latency window: p50, p95, p99, avg or max, picked by the user in Settings and starting at `defaults.json` `readout_aggregate` (`p95`, which is `rtt_ms`). It is that aggregate of the latency window's replies, ranked as above. A platform may let the user pick a longer window. The loss beside it covers the window, or the user's if that is longer, so it matches the Verdict's. The card names its aggregate unless it is `p50`.

The Verdict and the Path always use `rtt_ms`, whatever the card shows.
