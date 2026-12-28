# Network View

The main screen of a Check-up App, and on a TV the only one: what it shows about the Chosen Target ([`target.md`](target.md)) and the network, and in what order. A Monitor App doesn't draw it; its Panel's Network tab covers the network beside CPU, memory and disk.

It measures one Link at a time, the default route's or the one the options name. Results stay in memory: the app is never open long enough for a baseline, so it writes no History, and [`history.md`](history.md)'s Archives and graph ranges don't apply. Rounds, Pauses, the Settle Time and Link settle do. The graphs show `graph_window_s` and scroll back through `graph_history_s` ([`check-up.json`](../check-up.json)).

A phone or tablet has three more views of the same target, for its domain, its email and its services ([`lookups.md`](lookups.md)); this one is named Connection there.

A section with nothing to show is left out. The router and the provider keep their rows on the Path while nothing is measured, so what is below doesn't jump when they arrive.

## On a phone or tablet

The target box is at the top: a tap opens the presets and the recent targets, with Cancel beside them. The app then shows these, top to bottom:

1. **Options**, folded away ([`target.md`](target.md)).
2. **Verdict:** the headline of the network's Verdict, or of the target's own fault ([`plain-words.md`](plain-words.md)). It opens into the steps below. A Captive Portal Finding shows **Sign in** with it.
3. **Path** ([`path.md`](path.md)), ending at the target's lead check.
4. **Latency:** a line for each check that has answered.
5. **Checks:** each check's latency, loss and state.
6. **Addresses:** the target's, with the reverse name of each and which ones are measured.
7. **Public Address:** the connection, the provider, and a line per IP version. On Wi-Fi, a button shows the network's name where the OS gives it: the OS may ask for the location first, so only a tap asks. The app never reads the location, keeps the name in memory, and leaves it out of the report.
8. **Speed test** ([`speed-test.md`](speed-test.md)).
9. **Hop Traces** to the target ([`hop-trace.md`](hop-trace.md)).

## On a TV

One page, read from the sofa and moved with a remote:

- **First screen:** the Answer ([`plain-words.md`](plain-words.md)), the Path, a graph of two lines, router and target, with a legend, and the speed test, whose card is the button that runs it. A rise in both lines is the Wi-Fi's; in the target's alone, it is past the router. The target is changed in Settings.
- **Below it:** the Verdict's steps, the checks, the provider and Public Address, and the Hop Traces.

## The Verdict's steps

Every step the Verdict took, as a list, so a person sees what was checked and not only what failed. Steps that read the same numbers share a row:

| Row | Rules | Detail |
|---|---|---|
| Connected | `offline` | The connection |
| Taking measurements | `resuming`, `checking` | Only while one of them shows |
| Router answers | `gateway-unreachable`, `lan-unstable` | The Gateway's loss, or that it ignores ping and traffic through it arrives |
| No sign-in page | `captive-portal` | What the test page returned |
| Internet works | `internet-unreachable`, `isp-loss` | The least loss, or, while `isp-loss` fires, the {loss} its headline tells ([`verdict.md`](verdict.md), "Whose loss rule 5 tells"), so the two agree. Then the Reference Hosts by name, "not your target; one answering is enough" |
| IPv4 and IPv6 both work | `ipv6-broken`, `ipv4-broken` | The least loss of each |
| Ping isn't blocked | `icmp-filtered` | The least loss of ping and of HTTPS |
| Your DNS server answers | `dns` | Its loss and latency |
| {name} answers | the target's own fault | Each measured check's loss |

A row is **passed**; a **fault**, with its Finding's severity; **pending**, failing for less than `sustain_s`; **waiting**, with nothing to judge yet; or **skipped**, because a step above decided it or its members have no stats. The target's row is skipped while the network comes first.

## Asked by voice

Where the phone has a voice assistant or shortcuts, "Check the network" says the Verdict and doesn't open the app. A measuring app answers at once. A closed one measures for the Settle Time, one Diagnostics Round and `sustain_s`, about 8 s, answers and stops.

It says "All clear on {connection}.", or "{connection}, {where the trouble is}: {headline}." with the other Findings after "Also:". With nothing to judge yet it says "Still measuring. Try again in a few seconds."

## Report

One plain-text report, shared from Settings: the app and spec versions, the OS, the Verdict, the connection, each Probe's stats or reason, the Hop Traces, what each view shows of the Chosen Target, every request made for those views with its reply or how it failed, and the platform's crash reports where it has them. The person can hide addresses and names in it: a public IPv4 address then keeps its first three octets (`203.0.113.x`), a public IPv6 address its first two groups (`2001:db8::x`), hop names are dropped, and replies are left out, since a server may repeat the person's address and a registry can name a person.
