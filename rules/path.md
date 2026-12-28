# Path

The Path is one line from this device out to the internet: four stops, each with its latency and loss, in the color of its loss, so where the loss starts shows where the fault is, as PingPlotter's trace graph reads ([PingPlotter](https://www.pingplotter.com/fix-your-network/getting-started/the-trace-graph.html)). `vectors/path/*.json` is the authority: for each vector's `gateway`, `target` and `hops`, an implementation conforms when it produces `expected`, to within 0.01.

## Inputs

All three come from Diagnostics ([`probe-group.md`](probe-group.md)) on its Link, with the stats of [`probe-stats.md`](probe-stats.md). In a Check-up App the `target` is the Chosen Target's lead check and the `hops` its Hop Trace instead ([`target.md`](target.md)):

- **`gateway`:** the `gateway` member's `rtt_ms` and `loss`, or absent.
- **`target`:** the first Internet member in role order that has stats. Without one there is no Path.
- **`hops`:** the hop table ([`hop-trace.md`](hop-trace.md)) of the first `trace-*` member that has one, or absent.

A user's own Probe is none of these, even one aimed at the Gateway or drawn on the Latency graph. `vectors/path-inputs/*.json` is the authority for the choice: each lists `probes` with their `role` (`null` for a user's own) and `stat` (`null` without stats), and `hops` by the trace's URL; `expected` is the `target`'s URL and the `stops`, or `null` for no Path.

## Stops

In order; a stop without its input is left out.

| Stop | Shows | Latency, loss |
|---|---|---|
| `device` | The device as the platform names it ("This PC", "This Mac", "iPhone", "Apple TV") and the Link | None. Always `ok` |
| `gateway` | "Gateway" | The `gateway` member's; no loss while the Gateway ignores ping, below |
| `isp` | "ISP", or the provider's name where the app knows it | The ISP hop's `p95_ms` and `loss`; its loss counts only while the target's `loss > 0`, otherwise 0 |
| `target` | The member's `label` ([`probe.md`](probe.md)) | The target's |

A stop's severity: `crit` when `loss ≥ 0.2`, `warn` when `loss > 0`, otherwise `ok`. Each segment takes the color of the stop it reaches, so a fault colors the way in. Latency is shown as in [`probe-stats.md`](probe-stats.md), loss as a whole percent.

**A Gateway that ignores ping** carries traffic all the same, so its stop is `ok` and shows no loss, as the Verdict's rule 2 says ([`verdict.md`](verdict.md)). Here only the target is compared: the Gateway's loss is 100% and the target's < 50%, or the target's is < 5% and less than half the Gateway's. The way to a `local` target ([`target.md`](target.md)) needn't pass the Gateway, so with one the Gateway's loss always shows; such a vector has `"local": true`.

**The ISP hop** is the first hop past the home network: the first row, excluding the table's last (the host, or the farthest TTL tried), whose `addr` is not private (RFC 1918, IPv6 unique local), link-local or loopback. A CGNAT address (100.64.0.0/10) counts, since the ISP runs it. While the target's `loss > 0`, it is instead the first row from there on, still excluding the last, with an `addr` and `loss > 0`, if any: the stop shows where the loss starts, as the Verdict's "ISP problem" says, rather than a clean edge router ahead of it. A hop with no `addr` answers no trace and reads 100% lost, which says nothing about the path. With no such row there is no ISP stop.

Loss at a middle hop that the target doesn't share is a router rate-limiting replies to traces, not loss on the path ([RFC 4443 §2.4(f)](https://www.rfc-editor.org/rfc/rfc4443#section-2.4)), so it doesn't count.

## Where it shows

In the Network View ([`network-view.md`](network-view.md)), and on Windows and macOS in the Panel's Overview.
