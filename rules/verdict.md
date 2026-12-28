# Verdict rules

The Verdict is an ordered list of Findings, most severe first, and is never empty. Every platform implements these rules natively. The rules judge one moment; Settling then steadies that moment's Findings, so a blip doesn't change them; and the Verdict's state ([`verdict-state.md`](verdict-state.md)) decides whether there is a network to judge at all. The rules therefore assume a network path and measurements.

`vectors/verdict/*.json` is the authority for the rules: an implementation conforms when, for each vector's `input`, it produces the `expected` Findings with the same `domain`, `severity` and `headline`. `vectors/verdict-settling/*.json` is the authority for Settling (below).

## Input

- **`diagnostics`**: the Diagnostics members ([`probe-group.md`](probe-group.md)) in role order, each with its `role` and `url`. A network member carries its `stat` ([`probe-stats.md`](probe-stats.md)): `loss` (0–1), `rtt_ms`, `baseline_ms`, `jitter_ms`. A local member, and the Captive-portal member, carry `last`: the details of their last successful result ([`probe.md`](probe.md)). A member that is off or has no stats is absent, as is a `last` member that has never succeeded. With Diagnostics off there is no Verdict at all.
- **`upload_peak_bps`**: the highest upload rate in the `net` member's History recently. It stands in for the link capacity, which is unknown.
- **`via_vpn`**, optional, default `false`: whether the traffic goes through a VPN tunnel, such as a VPN app or a Tailscale exit node.
- **`captive_portal`**, optional, default `false`: the OS reports a captive network.

Each Internet role is judged by two hosts, and the one losing least is given here ([`probe-group.md`](probe-group.md), "Reference Hosts").

The network members all run on Diagnostics' Link. Other active Links show their state in the Panel, not in the Verdict.

## Captive portal signal

A sign-in page holds back the internet when `captive_portal` is `true`, or when the `captive-portal` member's last result has an `http_status` other than 204 or a `body_bytes` other than 0. That member fetches plain HTTP, which a portal can intercept, while it can't answer HTTPS without a certificate error. Nothing else implies a portal: failing HTTPS members don't.

## Roles

- **Gateway:** the `gateway` member.
- **Internet:** the `icmp-ip4`, `icmp-ip6`, `https-ip4` and `https-ip6` members. The Hop Trace and Public Address members feed the Panel, not the Verdict.
- **DNS:** the `system-dns` and `direct-dns` members.

A Gateway or Internet member only counts once it has a baseline or has recorded loss.

An Internet member's **family** is its role's: IPv4 for `-ip4`, IPv6 for `-ip6`. Its **host** is its URL's host.

Headlines are for someone who doesn't know what a Gateway or an ISP is, so none carries a URL, and only rule 6 names a host, without the brackets of an IPv6 address ([ADR 0015](../docs/adr/0015-one-plain-verdict-everywhere.md)). Which Probe failed is in the evidence each platform shows under the headline.

## Network rules, in order

| # | Condition | Finding |
|---|---|---|
| 1 | Gateway loss ≥ 50% and every Internet member's loss ≥ 50% | Crit `Lan` "Your router isn't answering". Stop evaluating network rules and the DNS rule. |
| 2 | Gateway loss ≥ 5%, and the Gateway isn't just ignoring ping (below) | `Lan` "Losing {loss} of packets on the way to your router". Crit when the Gateway explains most of a loss that would be Crit (below), otherwise Warn. |
| 3 | Best Internet loss past the Gateway ≥ 50% | Crit `Isp` "No internet from your provider" |
| 4 | Every ICMP Internet member's loss ≥ 50% and some HTTPS Internet member's loss < 5% | Warn `IcmpFiltering` "This network blocks ping; the web works" |
| 5 | Every Internet member has loss past the Gateway ≥ 5% | `Isp` "Your provider is losing {loss} of packets", or, with the Gateway unseen (below), `Internet` "Losing {loss} of packets on the way to the internet". {loss} is the worst ping's (below). Crit when its loss past the Gateway ≥ 20%, otherwise Warn. |
| 6 | The worst Internet member has loss past the Gateway ≥ 5%, and a member with another host has loss < 5% | Warn `Remote` "{bad} is losing {loss}; {good} is fine", naming their hosts |
| 7 | Otherwise: some Internet RTT > 3 × its baseline and more than 30 ms above it, while the `net` member's `up` > 1 MB/s and ≥ 80% of `upload_peak_bps` | Warn `SelfSaturation` "Upload saturated ({upload}/s): {rtt} ms vs {baseline} ms normal" |

## A Gateway that ignores ping

Many routers answer pings to themselves late or never, and carry everyone else's. So rule 2 compares pings to the Gateway with pings through it, and doesn't fire when either holds:

- Gateway loss is 100% and some Internet member's loss < 50%.
- *far* < 5% and *far* < half the Gateway loss, where *far* is the least loss of the ICMP Internet members, or of the HTTPS ones when there are none or rule 4's condition holds. HTTPS resends what is lost, so it speaks only where ping can't.

A platform that lists the rules says under this one that the Gateway ignores ping and that traffic through it arrives ([ADR 0017](../docs/adr/0017-a-gateway-may-ignore-ping.md)).

## Whose loss rule 5 tells

**Pings are counted.** An HTTPS member fails when any one of its several round trips is late, so its loss is not a share of packets: with 6% of pings lost, a third of HTTPS checks can fail. {loss} is that of the worst ICMP member. Where ping can't speak, because there is no ICMP Internet member or every one's loss ≥ 50%, it is that of the worst HTTPS member, or without one the worst ICMP member.

**The Gateway is unseen** when it doesn't count or its loss is 100%. Loss on the local network then looks the same as loss at the provider, so neither is blamed ([ADR 0022](../docs/adr/0022-loss-is-counted-in-pings.md)).

## Loss past the Gateway

What the local network loses, everything past the Gateway loses too, so rules 3, 5 and 6 judge an Internet member by its **loss past the Gateway**:

- While rule 2 fires, with a Gateway loss under 100%: `1 − (1 − loss) / (1 − gateway loss)`, and 0 where that is negative.
- Otherwise its `loss`.

It decides whether a rule fires, and rule 5's severity. Headlines show `loss` itself, the number beside each member on screen.

Rule 2 is Crit when all of these hold, so bad Wi-Fi leads the Verdict as the same loss at the ISP would:

- Gateway loss ≥ 20% and under 100%.
- Every Internet member's loss ≥ 5% and the worst's ≥ 20%.
- The best Internet member's loss past the Gateway ≤ the Gateway loss. Otherwise more is lost past it, and rule 3 or 5 leads.

Why: [ADR 0013](../docs/adr/0013-local-loss-is-not-the-isp-s.md).

## Captive Portal

When the captive portal signal is on, after rules 1 and 2: Warn `CaptivePortal` "This network wants you to sign in". The family rules, rules 3–7 and the DNS rule don't run: a portal explains Internet loss and hijacked DNS. Rule 1 still stops evaluation first, because an unreachable Gateway can't serve a sign-in page.

Wherever a platform shows this Finding, it offers **Sign in**, a button or link that opens the Captive-portal member's URL in the default browser, even with the member off. The portal intercepts that plain-HTTP request as it did the member's, so the browser lands on a fresh sign-in page rather than a redirect whose session may have expired.

## IPv4 and IPv6

Between rules 2 and 3, when Internet members of both families count:

| Condition | Finding |
|---|---|
| Best IPv6 loss ≥ 50% and some IPv4 loss < 5% | Warn `Isp` "IPv6 is broken here; IPv4 works" |
| Otherwise, best IPv4 loss ≥ 50% and some IPv6 loss < 5% | Crit `Isp` "IPv4 is broken here; IPv6 works" |

When one fires, rules 3–7 consider only the working family's members, so a broken family never reads as a remote host's problem.

Rules 3–7 are exclusive: the first that matches wins.

Rule 6 compares hosts, not members: ICMP lost to a host whose HTTPS is fine is not that host's problem, so `vectors/verdict/remote-same-host.json` is All clear.

**Choosing the member a headline speaks of.** "Worst" and "best" compare loss rounded to a whole percent, as it is shown. Among equals, the member first in role order wins. Rule 6's `{good}` is the first Internet member, in role order, whose host differs from `{bad}`'s and whose loss < 5%. Without this, two members losing the same shown amount name whichever is a fraction higher at that moment, and the headline flips between refreshes. `vectors/verdict/remote-loss-tie.json` covers the rounding.

## Through a VPN

When `via_vpn` is `true`, the Gateway is that of the Link carrying the tunnel ([`probe.md`](probe.md), "Hosts"), and the trouble the rules would place at the ISP or a ping filter sits in the tunnel or its exit, so these Findings change:

| Rule | Finding |
|---|---|
| IPv6 broken | Warn `Vpn` "Your VPN doesn't carry IPv6; IPv4 works" |
| IPv4 broken | Crit `Vpn` "Your VPN doesn't carry IPv4; IPv6 works" |
| 3 | Crit `Vpn` "No internet through your VPN" |
| 4 | Warn `Vpn` "Your VPN blocks ping; the web works" |
| 5 | `Vpn` "Your VPN is losing {loss} of packets", with rule 5's severity, whether or not the Gateway is seen |

The other rules are unchanged.

## DNS rule

A DNS member is bad when its loss ≥ 30% or its RTT > 250 ms. If the `system-dns` member is bad, the Finding is Warn `Dns` "Your DNS server is {slow ({rtt} ms) | losing {loss}}". A platform that shows its evidence says there whether the `direct-dns` member is fine.

## Local rules

They read the `last` of the `cpu`, `memory` and `disk` members: the Metrics of each one's last successful read, with the same meaning on every platform. A failed read raises no Finding, and an absent member none of its rules.

- **`cpu` `busy`**: the non-idle share of all logical CPUs, in %.
- **`memory` `pressure`**: the Memory Pressure level, `normal`, `warn` or `critical`, as the OS judges it. A platform whose OS reports no level derives it: on Windows, commit charge ≥ 90% of the commit limit is `critical`, otherwise `normal`.
- **`memory` `page_ins`**: bytes read from disk into memory per second, swap and mapped files included. Decompressing in-memory pages is not a page-in.
- **`disk` `disks`**: per physical disk, **`busy`**, the share of time with at least one request in flight, in %, and **`response_ms`**, the mean time per completed request, in ms. A platform that can only measure the mean number of requests in flight uses that, capped at 100%.

| Condition | Finding |
|---|---|
| `busy` ≥ 90% | Crit `LocalLoad` "CPU pinned at {cpu}%" |
| `pressure` is `critical` | Crit `LocalLoad` "Memory nearly exhausted" |
| Otherwise, `page_ins` ≥ 4 096 000 B/s | Warn `LocalLoad` "Paging heavily: {rate}/s from disk" |
| Some disk has `busy` ≥ 90% and `response_ms` ≥ 50 ms | Warn `LocalLoad` "Disk saturated: {busy}% busy, {ms} ms response", for the busiest such disk; on a tie, the first listed |

`pressure` `warn` raises no Finding. The paging threshold is 1000 pages/s of 4 KiB.

## Formatting

- Percentages are rounded to whole numbers.
- Milliseconds are rounded to whole numbers.
- Byte rates use 1000-based units with one decimal above 1 MB (`10.7 MB`).

If no rule fires, the rules give a single Ok `Clear` "All clear". Findings are sorted Crit, then Warn, then Ok; ties keep rule order.

## Settling

A rule's Finding shows in the Verdict only once the rule has fired for `sustain_s`, and stays until it has not fired for `hold_s` (`defaults.json` `verdict`: 5 s and 15 s). A one-second spike of paging or a pair of lost Rounds then never reaches the headline, and a fault that flickers on and off reads as one.

Each rule is tracked by its id:

| Id | Rule |
|---|---|
| `gateway-unreachable` | 1 |
| `lan-unstable` | 2 |
| `captive-portal` | Captive Portal |
| `ipv6-broken` | IPv6 broken |
| `ipv4-broken` | IPv4 broken |
| `internet-unreachable` | 3 |
| `icmp-filtered` | 4 |
| `isp-loss` | 5 |
| `remote-loss` | 6 |
| `upload-saturated` | 7 |
| `dns` | DNS |
| `cpu-pinned` | `busy` ≥ 90% |
| `memory-exhausted` | `pressure` is `critical` |
| `paging` | `page_ins` |
| `disk-saturated` | Disk saturated |

A rule's VPN headline keeps the id of the rule it replaces. All clear has no id: it is what a `Judged` Verdict shows when nothing does. A state's own Finding ([`verdict-state.md`](verdict-state.md)) isn't a rule's and never settles, but has an id for Records and Episodes, before these in order: `offline`, `resuming`, `checking`.

Each time the rules run, at time `at` in seconds:

- A rule's **run** is its unbroken series of runs that each gave its Finding; it starts at the first of them. A run of the rules without its Finding ends it.
- A rule **shows** when its run has lasted `at − start ≥ sustain_s`. `captive-portal` shows from its first run: it reports a state of the network, not a rate that one lost Round or one busy second can push past a threshold. A rule showing and firing shows the Finding it gave this time.
- A rule that showed and stopped firing is **held**: it keeps showing the last Finding it gave, unchanged, until `at − last ≥ hold_s`, where `last` is the time of its last Finding. Firing again while held makes it show the new Finding at once, without waiting `sustain_s`.
- Some rules keep others from running: `captive-portal` stops the family rules, rules 3–7 and DNS; `gateway-unreachable` stops the other network rules and DNS. When such a rule shows and is firing, the Findings the rules it stops still hold are dropped: they describe a network that is no longer there. Until it shows they stay, so an outage doesn't read as All clear while its rule waits `sustain_s`. When it is only held, it is dropped as soon as a rule it stops fires: the network it described is back, and the two never show together.

What Settling shows is the showing Findings, sorted as above, ties in the id table's order; with none, Ok `Clear` "All clear".

**When the rules run.** Once each Diagnostics interval while measuring, and never during a Pause. `at` comes from a clock that only moves forward, such as the OS's monotonic clock, so changing the wall clock can't stretch or cut a hold. Entering a state can end runs and drop held Findings (`verdict-state.md`, "Transitions"): each rule then waits `sustain_s` again, as after a launch.

Each `vectors/verdict-settling/*.json` lists `steps`, each with `at`, the rules' Findings then (`firing`, each with its `rule` id) and the `expected` Verdict. A step with `"after_pause": true` is the first run after a Pause ended. The vector's own `sustain_s` and `hold_s` apply.
