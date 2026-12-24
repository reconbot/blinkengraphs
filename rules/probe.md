# Probe

A Probe is anything blinkengraphs measures each Round, written as a URL. Its normalized URL is its identity: its History key, what a Probe Group lists, and what the CLI takes. `vectors/probe-url/normalize.json` is the authority for normalizing: each case's `url` must produce `expected`, or be refused where `expected` is null.

## Schemes

| Scheme | URL | Success | Details |
|---|---|---|---|
| `icmp` | `icmp://host` | An echo reply from the host | Reply TTL; on failure, the ICMP status |
| `tcp` | `tcp://host:port` | The handshake completes, or the host resets it | `open` or `closed` |
| `dns` | `dns://host[:port]` | Any DNS response, whatever its rcode | rcode |
| `http`, `https` | `https://host[:port]/path` | Any HTTP response, whatever its status | `http_status`, `body_bytes`, version, phase timings; on failure, the TLS or connection error |
| `trace` | `trace://host` | The host answered this Round ([`hop-trace.md`](hop-trace.md)) | Every Hop's TTL, address and RTT |
| `public` | `public://ip4`, `public://ip6` | An address was found ([`public-address.md`](public-address.md)) | The reading: state, address, ASN |
| `cpu` | `cpu://` | Its counters were read | `busy`, `cores` |
| `memory` | `memory://` | Its counters were read | `pressure`, `commit`, `page_ins` |
| `disk` | `disk://<id>`, `disk://all` | Its counters were read | Per disk: `busy`, `response_ms` |
| `net` | `net://<adapter>`, `net://auto` | Its counters were read | `down`, `up` (bytes/s), `errors`, `discards` |

The first six are network Probes, the last four local Probes. A local Probe's details are its Metrics, with the meanings in [`verdict.md`](verdict.md), "Local rules". There is no `udp` scheme: a bare UDP datagram gets a dependable answer only from a closed port, as ICMP port-unreachable, which hosts rate-limit and firewalls drop. A UDP service is tested with its own protocol, as `dns://` does.

## Hosts

A network Probe's host is one of:

- an IP literal, an IPv6 one in brackets;
- a name;
- `gateway`: the Gateway of the Probe's Link or, when that Link is a tunnel, of the Link carrying the tunnel. On a Link with no Gateway it doesn't resolve, so the Probe is not sent ([`probe-stats.md`](probe-stats.md)). A cellular Link has none, whatever first hop the OS reports: a carrier's router often ignores ping, and its loss would read as "Gateway unreachable: Wi-Fi or LAN problem" on a device with no LAN;
- `system`, in `dns://system` only: the OS resolver, asked a random name ([ADR 0004](../docs/adr/0004-system-dns-asks-a-random-name-under-microsoft-com.md)).

Every scheme takes every host form; `https://gateway/` is allowed and fails where the router's certificate can't be checked. `net://auto` follows the default route; with Diagnostics, its `via` ([`probe-group.md`](probe-group.md)).

**Names.** Every Probe looks its name up again every 60 s and whenever its Link changes, through the OS resolver. No scheme lets a library resolve the name on its own. While a name doesn't resolve, the Probe sends nothing.

## Parameters

Query parameters are part of the identity, because they change what is measured:

| Parameter | Schemes | Values | Default |
|---|---|---|---|
| `family` | network, except `public` | `auto`, `ip4`, `ip6` | `auto`: the first address the OS resolver returns, in its [RFC 6724](https://www.rfc-editor.org/rfc/rfc6724) order. An IP literal fixes its own family |
| `via` | network | `auto`, or an adapter | `auto`: the adapter carrying the default route |
| `name` | `dns`, except `dns://system` | A name | `defaults.json` `dns_query_name` |
| `type` | `dns` | A record type | `A` |
| `proto` | `trace` | `icmp`, `tcp:<port>` | `icmp` |

Local Probes take no parameters.

**`via`.** A Probe of any network scheme, a Hop Trace included, runs on one Link at a time: `auto` follows the default route, an adapter name stays on that adapter whichever carries the default route.

- An adapter goes by the name its platform's user can recognize: its alias on Windows (`Wi-Fi 2`), its interface on Linux and macOS (`en0`), its kind on iOS and tvOS (`Wi-Fi`, `Cellular`, `Ethernet`). An editor offers `auto` and the adapters to pick from.
- While the named adapter isn't up, the Probe sends nothing. It never falls back to another.
- A Probe's stats, graph and hop table are those of the Link it runs on, not of the Followed Adapter's, and the Panel names an adapter the user chose.

## Options

Options sit outside the URL, so changing one keeps the Probe's History:

| Option | Meaning | Default |
|---|---|---|
| `label` | The name the Panel shows, such as "Cloudflare IPv4" | The URL's host |
| `graph` | Series the Panel draws | Local Probes: all. Network Probes: `latency` and `loss`, except `dns` and `public`: none |
| `meter` | Series a Meter draws | Local Probes: all. Network Probes: none, except where `defaults.json` sets it |
| `interval_ms` | Time between Rounds | The group's interval |
| `timeout_ms` | How long a Round waits for its answer | `min(interval_ms, max_timeout_ms)` |
| `enabled` | Whether it runs | `true` |

`graph` and `meter` name series: a local Probe's Metrics, or `latency` and `loss` for a network Probe. A series the Probe doesn't yield is dropped, so an old config naming one still loads. Each Probe belongs to one Section by scheme: `cpu` to CPU, `memory` to Memory, `disk` to Disk, `net` and `public` to Network, every other network scheme to Latency.

`cores` is each logical CPU's busy share over the last Round, in the OS's processor order. It is always on a CPU Meter, whatever its `meter` lists, and never graphed: History keeps none of it, and `graph` drops it. A CPU Meter draws one bar per logical CPU, newest Round only, in place of the scrolling `busy` graph; its readout stays `busy`. Each bar takes the same warn and crit colors as `busy`. Where a Panel draws `busy`, it may draw the cores behind it.

## HTTP and HTTPS

An `https` Probe checks an IP host against the certificate's IP addresses, as Cloudflare's for `1.1.1.1` lists them. Each Round opens a new connection and sends a `HEAD` request, so it measures the TCP handshake, the TLS handshake and the server's answer; the RTT runs from the start of the connection to the arrival of the response headers. The Captive-portal member sends a `GET`, because a portal shows itself in the body ([`verdict.md`](verdict.md)).

## DNS

`dns://system` measures the lookup an app's first visit to a site waits for: the configured resolver going upstream ([ADR 0004](../docs/adr/0004-system-dns-asks-a-random-name-under-microsoft-com.md)). Each Round resolves `<label>.<system_dns_domain>` through the OS resolver, where `<label>` is 12 fresh random characters from `a`–`z` and `0`–`9`. A name never asked before misses every cache, so the resolver must ask the domain's name servers.

`system_dns_domain` must be a registered domain whose own name servers answer for it. A name under a domain that doesn't exist can be answered from cache once the parent is known missing ([RFC 8020](https://www.rfc-editor.org/rfc/rfc8020)). It also has:

- Name servers run by no operator of a default resolver, so no resolver answers from its own zone.
- No DNSSEC, or compact denial, so a resolver can't synthesize NXDOMAIN from cached proofs ([RFC 8198](https://www.rfc-editor.org/rfc/rfc8198)).
- No wildcard record, so every random name gets NXDOMAIN.

Every other `dns://` Probe sends its `name` and `type` straight to its host over UDP, where a cached answer measures the path to that resolver.

## Results

Each Round of a Probe records one result: `at`, `status` (`success` or `failure`), `rtt_ms` on a network success, and its scheme's details. A failure is a timeout or an error: a TLS failure is a failure, with its reason in the details. Stats are in [`probe-stats.md`](probe-stats.md).

A Probe that sends nothing records nothing: denied by the OS (Local Network Privacy), a name that doesn't resolve, a `via` adapter that isn't up, or no route for its family on its Link. The platform shows why outside the Verdict.

## Normalizing

Every platform normalizes a URL when it reads one from a user, a config or the CLI:

1. Scheme lowercased. A network Probe's host lowercased; a local Probe's host (disk or adapter) kept as given.
2. An IPv6 literal written in [RFC 5952](https://www.rfc-editor.org/rfc/rfc5952) form, in brackets.
3. Default ports dropped: 80 for `http`, 443 for `https`, 53 for `dns`. `tcp` needs a port.
4. An empty path becomes `/` for `http` and `https`, and is dropped for every other scheme.
5. Parameters at their default dropped, the rest sorted by name. A DNS `type` is uppercased.
6. `disk://` becomes `disk://all`, `net://` becomes `net://auto`.

A URL is refused when its scheme is unknown, a parameter is unknown, not taken by its scheme or outside its values, `public`'s host is not `ip4` or `ip6`, `family` contradicts an IP literal, `system` is used outside `dns://`, `dns://system` has a `name`, a bare IPv6 literal lacks brackets, or a local Probe has a host it can't take (`cpu`, `memory`).
