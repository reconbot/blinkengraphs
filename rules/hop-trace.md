# Hop Trace

A Hop Trace is a `trace://` Probe ([`probe.md`](probe.md)): each Round sends one packet per TTL towards its host, in the style of mtr. The Round succeeds when the host answered, with `rtt_ms` the host's RTT, and fails when it didn't; that result feeds the Probe's stats ([`probe-stats.md`](probe-stats.md)) like any other. The hop table below is its details. Like any Probe it runs on one Link, the default route's or the one its `via` names ([`probe.md`](probe.md), "Parameters"), so a trace on another adapter is another Probe with a hop table of its own. `vectors/hop-trace/*.json` is the authority: feeding each vector's `ticks` in order must produce the `expected` hop table, to within 0.01.

## Sweeping

- A sweep, one per Round, sends TTL 1 up to `max_ttl` (30) in parallel and waits up to the Probe's `timeout_ms`.
- A reply from the host itself marks that TTL `reached`. The path length is the lowest reached TTL.
- Once the path length is known, later sweeps stop at it. Every `full_sweep_every_s` (30) one sweep goes back to `max_ttl` in case the path grew.
- `proto=icmp`, the default, needs no privilege on any platform. `proto=tcp:<port>` uses a TTL-limited connect and reads the ICMP error the OS reports.

A Hop Trace runs only over an IP version the path carries natively. Through translation (464XLAT, NAT64) the routers before the translator can't answer: on an IPv6-only path the IPv4 trace shows nothing but its host, so it is not sent, and the IPv6 trace shows that path instead.

## Recording

Each result is `(ttl, addr, rtt_ms, reached)`, where `addr` is the router that answered and both it and `rtt_ms` are absent on a timeout. `rtt_ms` is whole milliseconds, rounded as in [`probe-stats.md`](probe-stats.md).

- A hop keeps its last non-absent `addr`.
- A hop keeps its last `hop_window` (60) results.
- When a result is `reached`, rows with a higher TTL are deleted.

## Hop table

Per TTL, over that hop's kept results:

| Column | Definition |
|---|---|
| `sent` | Results kept |
| `loss` | `1 − replies / sent` |
| `last_ms` | The newest result's RTT, absent if it timed out |
| `best_ms`, `avg_ms`, `worst_ms` | Minimum, mean and maximum of the replies |
| `p95_ms` | 95th percentile of the replies among the hop's last `latency_window` (10) results, ranked as in [`probe-stats.md`](probe-stats.md). The Path's ISP stop shows it ([`path.md`](path.md)) |

## Latency graph

Each Hop's row carries a small graph of its latency over the last `hop_window` sweeps, so a spike shows when it happened and at which Hop it began. `vectors/hop-latency/*.json` is the authority: feeding each vector's `ticks`, one sweep each, must produce the `expected` `rtts` per TTL.

- `rtts` has one entry per sweep the trace has made, up to the last `hop_window`, oldest first. The entry is absent where the Hop timed out or that sweep didn't send its TTL, so every row's entries line up by sweep.
- The newest sweep is at the right edge, and the width is `hop_window` sweeps even before that many are made.
- An absent entry breaks the line. A reply with none beside it is a dot.
- Every Hop in a table shares one vertical scale, from 0 to a round number no lower than the highest RTT drawn, which the table names. A spike then stands as tall at each Hop it passes through, and a Hop's own small jitter doesn't look like one.
- Where there is a pointer or touch, reading one Hop's graph reads the whole table: every Hop marks that sweep and shows its RTT in it, a dash where the entry is absent, and the table says how many Rounds ago it was.

A latency spike that starts at one Hop and shows at every later one is on the way to that Hop. One that shows at a single middle Hop is that router being slow to answer, not the path. A silent Hop has no graph.

## Silent hops

A hop with no `addr` is *silent*: no router has answered at that TTL. Firewalls, VPNs and routers that drop TTL-expired packets leave runs of them, often up to `max_ttl` when the Target is never reached.

The hop table shows each run of two or more consecutive silent hops as one row naming its TTLs, such as `hops 4–7 · no reply`. A single silent hop keeps its own row. A hop that has answered even once has an `addr` and is never folded in. This is display only: the table above, and its vectors, keep one row per TTL. `vectors/hop-display/*.json` gives each vector's `hops` (`ttl`, `addr`) and the rows to show, where a folded run is `{"from", "to"}`.

## Names

When `hop_trace.reverse_dns` is true (`defaults.json`), each Hop's address is looked up by reverse DNS (a PTR query) through the system resolver, as mtr does.

- Once per address, cached for the session, including addresses that have no name.
- Off the probing path: a lookup never delays a sweep or changes a hop's stats.
- The hop table shows the name, or the address while there is none; the address stays available beside it. Names are for display only and never feed the Verdict.
