# Network View

What the Network View shows, and in what order, on every platform: the iOS app's one screen, and on Windows and macOS a window of its own, opened from the Surface's menu or the Panel. It explains the network only. CPU, memory, disk and their processes stay in the Panel.

Each section shows the default-route Link unless the user picks another in Networks. A section with nothing to show is left out, not drawn empty.

## Sections, top to bottom

1. **Verdict:** the settled Findings ([`verdict.md`](verdict.md)) whose Fault Domain is not Local Load, worst first, each with its headline; with none, the all-clear headline. Names the Link it judges ("Wi-Fi"). A Captive Portal Finding shows **Sign in** with it.
2. **Connection:** facts about the default route: its interfaces, IPv4 and IPv6, the Gateway, a VPN, and whether the OS calls the Link metered.
3. **Path:** this device, the Gateway, the ISP and the target in one line ([`path.md`](path.md)).
4. **Networks:** each Link with results in the chosen range, the default route first. Each Link measured now shows its own worst severity and headline; another shows when it was last measured. Picking one shows it in Latency; picking the default route shows it again. A platform that measures one Link at a time still lists the others it measured before.
5. **Latency:** a graph of every graphed `latency` series of the shown Link, over the ranges in [`history.md`](history.md) ("Graph ranges"), with its route-change markers. **Compare networks** draws one Probe's line per Link instead.
6. **Probes:** one card per scheduled network Probe, in Probe Group order: its name, current RTT, loss and jitter ([`probe-stats.md`](probe-stats.md)), and a sparkline over the chosen range. A Probe that sent nothing shows why ([`probe.md`](probe.md), "Results"), such as `denied` or `unresolved`.
7. **Public Address:** each scheduled `public://` reading ([`public-address.md`](public-address.md)).
8. **Hop Traces:** one table per `trace://` Probe, each Hop with its latency graph ([`hop-trace.md`](hop-trace.md)).

## Report

The view copies a plain-text report: the app and spec versions, the OS, the Verdict, the Connection facts, each Probe's stats or reason, and the Hop Traces. A redacted copy can be pasted in public: a public IPv4 address keeps its first three octets (`203.0.113.x`), a public IPv6 address its first two groups (`2001:db8::x`), and hop names are dropped. Targets and private addresses identify nobody, so they stay.
