# The Chosen Target

A Check-up App measures one Chosen Target: what the person typed, pasted or picked. So does a computer's command line, by the same rules ([`cli.md`](cli.md)). Its Target Checks run beside Diagnostics ([`probe-group.md`](probe-group.md)), which goes on judging the network. The Verdict on the network and the Chosen Target's own fault are then put together, the network first. [`check-up.json`](../check-up.json) holds the presets, options and limits.

## Reading what was typed

`vectors/target/read.json` is the authority: each case's `text` gives `expected`, or is refused where that is `null`.

- **Accepted:** a name, an IP address, `host:port`, or a link of any scheme. A link's path, query and user are dropped: they may be private, and no check needs them. The host is normalized as in [`probe.md`](probe.md), "Normalizing", without brackets, and one trailing dot goes.
- **`port`:** as typed, or `null` at an `http` or `https` link's default.
- **`scheme`:** `http`, or `https` with a port that isn't 443; otherwise `null`. A plain `https` link is the same target as its bare host.
- **A preset's name,** in any case, is that preset, and so is its host. The host is a domain wherever there is one, never an address, so that the Domain view has something to look up ([ADR 0024](../docs/adr/0024-presets-are-domains.md)). `system` is refused, since it is no host.
- **`name`:** what the app calls it. The host, or the preset's name for its host and for either of its addresses.
- **`text`:** what the text box holds. Read again, it gives the same target.
- **`local`:** whether it is on the person's own network: `gateway`; a private (RFC 1918, IPv6 unique local) or link-local address; a name with no dot, or under `.local`, `.lan` or `.home.arpa`.

The app starts on the first preset, then on the last target used. It remembers the last `recent_targets` typed, newest first and without presets, and lists the presets apart from them.

**From one target to another.** On a phone or tablet the target can also be picked from what the app shows:

- A target that is a subdomain, and no preset, offers the domain above it ([`lookups.md`](lookups.md), "Names").
- Each hostname a Lookup found offers itself: a certificate name, an alias, a reverse name, a name server, a mail server, a service's server. A stranger wrote it, so it is offered only when it reads as that same host and nothing else. A wildcard, a preset's name and the target itself offer nothing.

## Options

| Option | Values | Effect |
|---|---|---|
| `via` | `auto` or an adapter ([`probe.md`](probe.md), "Parameters") | Every check, the traces and Diagnostics go out on it |
| `interval_ms` | One of `intervals_ms` | Every check, and the least interval of every Diagnostics member. The Verdict still runs each second, or at the interval if that is shorter |
| `ip_version` | `both`, `ip4`, `ip6` | Checks, traces and Diagnostics members of the other version don't run. Both Public Address members always do |
| `off` | Any of `ping`, `web`, `dns`, `port` | Those checks don't run |
| `port` | A port | The TCP check's, where none was typed |

## Target Checks

`vectors/target-checks/*.json` is the authority: `target` and `options` give the `checks` in order with their labels, the `traces`, and the Reference Hosts by role.

| Check | Label | Probe | IP versions |
|---|---|---|---|
| `ping` | Ping | `icmp://` | each |
| `web` | HTTPS, or HTTP for an `http` link | `https://` or `http://`, with a link's port | each |
| `dns` | DNS | `dns://` | the first |
| `port` | TCP {port} | `tcp://`, for a port typed without `http` or `https`, or the option's | the first |

- An address has its own IP version only, a preset's too. A name has both, set by `family`. The Gateway's checks carry no `family`, so its ping is Diagnostics' own Probe and runs once.
- Where a check runs over two versions, the label ends in " IPv4" or " IPv6".
- A Hop Trace runs to the target over each version, and Diagnostics' own traces don't run. The Gateway is not traced: it is the first hop.
- Every check is listed whether or not it answers. The target may not run that service, or a bad network may be hiding it, and the app can't tell which.

## Reference Hosts

The internet is judged by hosts known to answer, never by the Chosen Target ([`probe-group.md`](probe-group.md), "Reference Hosts"). With a Reference Host as the target, by its preset or either of its addresses, the other decides alone.

## How a check stands

| State | When | Shown |
|---|---|---|
| not sent | It sent nothing: `denied`, `unresolved`, `unreachable` ([`probe.md`](probe.md), "Results") | Why |
| waiting | It has never answered on this Link since the app opened | "no answer yet"; it keeps trying |
| measured | It has answered, and has stats | Its latency and loss, all lost included |

Only a measured check counts below. The **lead** check speaks for the target on the Path ([`path.md`](path.md)): the first measured one with `loss` < 50%, or else the first measured one.

## The target's own fault

From the measured checks, in order; the first that matches wins. {name} is the target's, {loss} the worst check's, and "losing" is `loss` ≥ 5%.

| When | Finding |
|---|---|
| No check is losing | none |
| Every check lost everything | Crit `Remote` "{name} stopped answering" |
| Every check's loss ≥ 50% | Crit `Remote` "{name} is losing {loss}" |
| Some check's loss ≥ 50% | Warn `Remote` "{name} stopped answering {labels}", naming each |
| Only ping and web checks of one IP version are losing, and one of the other version is measured | Warn `Remote` "IPv6 to {name} is losing {loss}; IPv4 is fine", or the reverse |
| Otherwise | Warn `Remote` "{name} is losing {loss} of {label}", for the worst check |

DNS and TCP run over one version, so a loss there compares nothing.

## The network first

`vectors/target-verdict/*.json` is the authority. Each step gives the Verdict's state (`Judged` where left out), the `network` Findings it shows, and the `checks` by label: stats, `waiting`, or why nothing was sent. `expected` is what the app shows:

| `shows` | When |
|---|---|
| `network` | The state isn't `Judged` ([`verdict-state.md`](verdict-state.md)), or a network Finding explains the target's silence |
| `fault` | The target's own fault, after Settling with the Verdict's `sustain_s` and `hold_s` ([`verdict.md`](verdict.md), "Settling") |
| `fine` | Some check is measured |
| `waiting` | None is: say so, never "All clear" |

These network Findings explain it, by rule id:

- `gateway-unreachable` and `lan-unstable`: any target.
- `dns`: a target given by name.
- `captive-portal`, `ipv6-broken`, `ipv4-broken`, `internet-unreachable` and `isp-loss`: a target that isn't `local`.

The rest explain nothing. `remote-loss` there is a Reference Host's own loss, which nobody asked about, so a Check-up App leaves it out of the Verdict it shows.

`network` resets the fault's Settling, and so does a new Chosen Target.
