# Plain words

A Check-up App speaks to someone who doesn't know what a Gateway is. It judges nothing new: it words what the Verdict ([`verdict.md`](verdict.md)) and the Chosen Target's judge ([`target.md`](target.md)) found. A phone or tablet shows the plain headline; a TV, read from across a room by whoever is there, shows the Answer.

## Headlines

`vectors/plain-words/headlines.json` is the authority: each Finding gives the headline shown.

| Rule | Headline | Through a VPN |
|---|---|---|
| `resuming`, `checking` | Taking measurements | |
| `gateway-unreachable` | Your router isn't answering | |
| `lan-unstable` | Losing {loss} of packets on the way to your router | |
| `captive-portal` | This network wants you to sign in | |
| `ipv6-broken` | IPv6 is broken here; IPv4 works | Your VPN doesn't carry IPv6; IPv4 works |
| `ipv4-broken` | IPv4 is broken here; IPv6 works | Your VPN doesn't carry IPv4; IPv6 works |
| `internet-unreachable` | No internet from your provider | No internet through your VPN |
| `icmp-filtered` | This network blocks ping; the web works | Your VPN blocks ping; the web works |
| `isp-loss` | Your provider is losing {loss} of packets | Your VPN is losing {loss} of packets |
| `dns` | The Verdict's, up to its semicolon | |

Any other keeps its own. No headline carries an address or a URL.

Under a target's fault on one IP version ([`target.md`](target.md)): "IPv4 works, so you may not notice. The loss could be at {name} or in your provider's IPv6.", with "network's" for "provider's" when the target is `local`. The checks can't tell which, so neither is blamed.

## The Public Address line

One line per IP version, from its reading ([`public-address.md`](public-address.md)), whether the OS says the network carries that version, and what holds the lookup back. `vectors/address-line/lines.json` is the authority. The first row that matches wins:

| When | Line | Note |
|---|---|---|
| `blocked` is `offline` | Offline | |
| `blocked` is `sign-in` | Known after you sign in | |
| `blocked` is `pinned`: the option `via` isn't `auto` | Not looked up | Only while Connection in Advanced is Automatic. |
| Not supported | Not supported by this network | With an IPv4 address in the reading: "IPv4 sites see {address}, shared by your provider." |
| No reading yet | Looking it up… | |
| `none` or `nat64` | Couldn't get it | |
| `differ` | The HTTPS address | DNS lookups leave from {dns}. |
| Otherwise | The address | |

## The Answer

A severity, a headline, a reason, something to try, and sometimes a second fault. `vectors/answer/*.json` is the authority for all but what to try. Each `input` has the Diagnostics members' stats by role, from which the Verdict's rules give the Findings; the `checks` over one IP version; the `device` name; the `connection` (`wifi`, `ethernet` or `other`); and, where known, the `provider`'s name and a `speed` ([`speed-test.md`](speed-test.md)). `expected` is the Answer once everything has settled. A `severity` of `null` means nothing is judged, and is drawn as `Checking` is ([`verdict-state.md`](verdict-state.md)).

**The nearest fault leads.** The Verdict lists the most severe first. The Answer takes the first of these that shows: `gateway-unreachable`, `captive-portal`, `internet-unreachable`, `ipv4-broken`, `lan-unstable`, `isp-loss`, `dns`, `remote-loss`. With none, the target's fault, then "no answer yet", then working. A filtered ping or broken IPv6 alone stops no app, so neither is an Answer.

**When `lan-unstable` shows,** pings to the router are compared with pings through it. *near* is the Gateway's loss. *far* is the least loss of the ICMP Internet members, or of the HTTPS ones where ping is filtered or not measured. The loss past the router is `beyond = max(0, 1 − (1 − far) / (1 − near))`.

| When | Then |
|---|---|
| *near* is 100% | Leave `lan-unstable` out: the router ignores pings |
| *far* < 5% and *far* < *near* / 2 | Leave it out: the router is slow to answer its own pings |
| `beyond` ≤ *near* | It leads, and every fault but `captive-portal` is dropped. When `beyond` ≥ 10%, the second fault is "{provider} is losing data too." |
| Otherwise | The other faults lead; with none, it stays |

**Words.** {local} is "Your Wi-Fi", "Your Ethernet connection" or "Your home network", by `connection`. {provider} is the name, or "Your internet provider"; a name over 40 letters after [NFKC](https://www.unicode.org/reports/tr15/), or holding a character of category So, is left out, because a registry wrote it.

| Answer | Severity | Headline | Reason |
|---|---|---|---|
| State `Off` | none | Diagnostics is off | Without it the app can't tell where a fault is. |
| `Paused`, `Checking` | none | Checking your connection… | This takes a few seconds. |
| `Offline` | Crit | This {device} isn't connected | It has no Wi-Fi or Ethernet connection. |
| Any network fault through a VPN | the Finding's | Your VPN is the problem | Traffic gets as far as the VPN, and doesn't come through it properly. |
| `gateway-unreachable` | Crit | {local} isn't working | This {device} can't reach your router, so it can't reach anything else. |
| `captive-portal` | Warn | This network wants you to sign in | A sign-in page is holding back the internet. |
| `internet-unreachable` | Crit | Your internet is down | {router fine}Nothing past it answers. |
| `ipv4-broken` | Crit | Your internet is half down | {router fine}Only addresses of the newer kind, IPv6, answer, and many apps need the older kind. |
| `lan-unstable` | Crit from 20% to the router, else Warn | {local} is dropping data | {loss} of what this {device} sends to your router gets lost.⏎Everything past the router suffers from it. |
| `isp-loss` | the Finding's | {provider} is losing data | {router fine}The loss starts past it. |
| `dns` | the Finding's | Apps can't find their servers | Your DNS server, which turns names like example.com into addresses, is slow or not answering. |
| `remote-loss` | the Finding's | One site is having trouble | Your internet is fine: other sites answer. |
| Target's fault | the Finding's | the Finding's | Your internet is fine, so the problem is at {name}. For a `local` target, "{local} is fine, …". On one IP version, the note above |
| No check has answered | none | No answer from {name} yet | Your internet is fine. The app keeps trying. |
| No check's name resolves | none | No address found for {name} | Your internet is fine. Check the name. |
| Working | Ok | Your internet is working, or "{name} is working" for a `local` target | {name} answers in {rtt} ms, the lead check's. The first preset is "The internet" |

- {router fine} is "{local} is fine: your router answers in {rtt} ms.⏎", and empty while the router isn't measured or loses 5% or more. Without it the reason names the router itself: "Nothing past your router answers.", "Data sent past your router gets lost."
- `lan-unstable` still held after its loss fell under 5% reads "It lost data on the way to your router moments ago."
- **A sentence with a live number ends its line** (⏎), and the layout keeps room for three digits, so "9 ms" becoming "12 ms" moves nothing.

**What to try** is each platform's, since it names that system's own settings: one or two steps the person can take, from the device maker's advice where it has some. Working, no answer yet, and loss on one IP version suggest nothing.
