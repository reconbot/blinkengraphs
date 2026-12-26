# One Probe model (10.0.0)

Status: accepted. The rules now carry it: [`rules/probe.md`](../rules/probe.md), [`rules/probe-group.md`](../rules/probe-group.md), [`rules/probe-stats.md`](../rules/probe-stats.md), [`rules/verdict.md`](../rules/verdict.md). Where this record and the rules differ, the rules win. It keeps the reasons.

Today each kind of measurement has its own special cases:

- Probe Group rows carry protocol columns.
- The captive-portal check and Public Address sit outside the Probe model.
- `system-dns` and `gateway` have their own normalizing rules.
- The Verdict classifies Probes by target name.
- HTTPS alone has `failed`.
- The tray and the CLI parse targets differently.

This proposal gives every measurement one shape.

## Probe

A Probe is a URL plus display options. The normalized URL is its identity: its History key, and what the CLI takes.

| Scheme | URL | Success | Details |
|---|---|---|---|
| `icmp` | `icmp://host` | An echo reply from the host | Reply TTL; on failure, the ICMP status |
| `tcp` | `tcp://host:port` | The handshake completes, or the host resets it | `open` or `closed` |
| `dns` | `dns://host` | Any DNS response | rcode |
| `http`, `https` | `https://host[:port]/path` | Any HTTP response | Status, version, phase timings; on failure, the TLS or connection error |
| `trace` | `trace://host` | The host answered this Round | Every Hop's TTL, address and RTT |
| `public` | `public://ip4`, `public://ip6` | An address was found | Address and ASN. Both lookups (`rules/public-address.md`) run inside the one Probe; how they compare is a detail |

Every scheme takes the same host forms and the same options.

**Host forms:**
- an IP literal (an IPv6 one in brackets);
- a name;
- `gateway`, the Link's Gateway;
- `system`, valid only in `dns://system`: the OS resolver, asked a random name (ADR 0004).

**Query parameters**, part of the identity because they change what is measured:
- `family=auto|ip4|ip6`, default `auto`. An IP literal fixes its own family. `auto` takes the first address the OS resolver returns, in its RFC 6724 order. It is no longer "the platform's choice".
- `via=auto|<adapter>`, default `auto`, which follows the default route. A Probe runs on one Link at a time. Diagnostics sets `via` once for the whole group, because the Verdict judges one Link.
- Scheme-specific parameters: `dns` takes `name=` and `type=`, defaulting to `dns_query_name` and `A`; `trace` takes `proto=icmp|tcp:<port>`.

**Display options**, outside the URL: `label`, and `graph` (whether the Panel draws it).

**Interval:** each Probe has an interval, defaulting to its group's. The timeout is `min(interval, max_timeout_ms)`.

**Names:** every Probe looks its name up again every 60 s and whenever its Link changes. No scheme lets a library resolve the name on its own.

## Result

Each Round records one result per Probe: `at`, `status` (`success` or `failure`), `rtt_ms` on success, and the scheme's details. A Probe that sends nothing records nothing and keeps no window: denied by the OS, unresolved, or no route for its family on its Link. The platform shows why outside the Verdict.

`loss` is `failures / window`. `failed` is removed: a TLS failure is a failure, with its reason in the details.

## Probe Groups

A Probe Group has a name, an on/off switch, a default interval, and a list of Probes. Users add, remove and reorder Probes in their own groups.

**Diagnostics** is a built-in group. Its members are fixed: they can't be added or removed. Their hosts and options can be changed, and the group has one `via`. Turning the group off stops every member and removes the Verdict.

| Role | Default |
|---|---|
| Gateway | `icmp://gateway` |
| Internet ICMP, IPv4 | `icmp://1.1.1.1` |
| Internet ICMP, IPv6 | `icmp://[2606:4700:4700::1111]` |
| Internet HTTPS, IPv4 | `https://1.1.1.1/` |
| Internet HTTPS, IPv6 | `https://[2606:4700:4700::1111]/` |
| Hop Trace, IPv4 | `trace://1.1.1.1` |
| Hop Trace, IPv6 | `trace://[2606:4700:4700::1111]` |
| System DNS | `dns://system` |
| Direct DNS | `dns://1.1.1.1` |
| Captive portal | `http://cp.cloudflare.com/generate_204` |
| Public Address, IPv4 | `public://ip4` |
| Public Address, IPv6 | `public://ip6` |

## The Verdict

The Verdict is the outcome of the Diagnostics Probes. It reads them by **role**, never by target name:

| Today | With roles |
|---|---|
| "target is `gateway`" | the Gateway role |
| "any other target except `system-dns`" | the Internet roles |
| An IP literal's version | each role's family, so a name counts too |
| `system-dns` | the System DNS role |
| The rule ending "; 1.1.1.1 answers fine" | the Direct DNS role |
| A separate GET of `captive_portal_url` | the Captive-portal role. Its last result's status ≠ 204, or a non-empty body, sets `captive_portal`. The OS's own captive signal still counts too. HTTPS failures no longer imply a portal: the Captive-portal role alone decides |

Rule order, thresholds and headlines stay as they are, except where the open questions below change them.

## CLI

`blinkengraphs probe URL...` takes any Probe URL, local ones included. `ping` is removed, with no alias. A Hop Trace is a `trace://` Probe with its own result each Round. That replaces the CLI's trace-alongside-a-ping. The tray records every Probe in History. The CLI records nothing unless given `--log`, which writes the same result records.

## Migration

Nothing is migrated. Upgrading to a platform release on 10.0.0 resets the config to the defaults and clears History.

## Decided

- A user may change a Diagnostics member's host.
- Diagnostics has one `via` for the group.
- Only the Captive-portal role decides `captive_portal`.
- Public Address is one Probe per IP version.
- `udp://` is dropped. A generic UDP datagram gets a dependable answer only from a closed port, as ICMP port-unreachable, which hosts rate-limit and firewalls drop. A protocol-specific Probe (`dns://`; later NTP, STUN or QUIC as needed) is the way to test a UDP service.

## Settled in grilling, round 1

- **`gateway` behind a tunnel:** the host `gateway` is the Gateway of the Probe's Link, or, when that Link is a tunnel, of the Link carrying the tunnel. The Verdict's VPN exception for Gateway Probes goes.
- **Verdict context:** `path_up`, `via_vpn`, `since_pause_s` and the OS's captive signal stay inputs the platform supplies. `upload_peak_bps` comes from the `net://` Probe's History.
- **`trace://` result:** success when the Target answered that Round, with `rtt_ms` the Target's RTT. The Hop table keeps `rules/hop-trace.md`.
- **Disks:** Diagnostics has one `disk://all` member whose result carries each disk's values.
- **Members on and off:** each Diagnostics member has an on/off option and can't be deleted. An off member is absent from the Verdict.
- **Shared URLs:** one URL with one `via` is one measurement and one History series, whichever groups list it. Each group shows it with its own options, and the shortest interval runs.
- **Default group:** it starts empty.
- **Defaults for `graph` and `meter`:**
  - every local Probe has both on;
  - network Probes graph, except `dns://` and `public://`;
  - only the Internet ICMP IPv4 member has a meter. It replaces `primary`.

## Settled in grilling, round 2

- **Followed Adapter:** it is Diagnostics' `via`, with `auto` meaning the default route. The adapter pin becomes that `via`, and `net://auto` follows it.
- **Timeout:** each Probe has a `timeout` option, defaulting to `min(interval, max_timeout_ms)`. History's grace for late results is per Probe: `⌈timeout⌉ + 1` seconds.
- **Window:** `max(recent_window_s, 3 × interval)`. Latency later got its own, shorter one ([ADR 0012](adr/0012-latency-is-p95-everywhere.md)).
- **Default intervals:** the captive-portal Probe every 60 s, `public://` every 300 s, every other default Probe every 1 s.
- **Readouts:** merged into `graph` and `meter`, which name the Probe's series: Metrics for a local Probe, `latency` or `loss` for a network Probe. Readout leaves the vocabulary.
- **History keys:** one series of one Probe on one Link, named `<url>#<series>`, such as `cpu://#busy`. History is cleared on upgrading to 10.0.0; nothing is migrated.
- **Local rules:** each reads its Probe's last successful result. A failed counter read raises no Finding.

## Local Probes

The Metrics become Probes as well. Diagnostics holds CPU, memory, disk and network traffic too, so every Finding comes from Diagnostics.

| URL | Yields |
|---|---|
| `cpu://` | busy (kernel and run queue until [ADR 0006](adr/0006-headlines-name-urls-and-cpu-reports-busy.md)) |
| `memory://` | pressure, commit charge, page-ins |
| `disk://<id>`, `disk://all` | busy, response time |
| `net://auto`, `net://<adapter>` | one interface's down and up bytes/s, errors and discards; `auto` follows the default route |

A local Probe succeeds when its counters were read. Its result carries a value per Metric instead of an RTT. Its interval defaults to `system_interval_ms`. Archive Rows already store Metrics and Probes alike.

In the vocabulary:
- Probe becomes anything measured each Round, in two families: network and local.
- Metric stays, as a series a local Probe yields.
- Sample is retired.

## Sections

The five Sections stay, and each Probe belongs to one by kind:

| Section | Probes |
|---|---|
| CPU | `cpu://` |
| Memory | `memory://` |
| Disk | `disk://` |
| Network | `net://` |
| Latency | `icmp`, `tcp`, `dns`, `http`, `https`, `trace` |

`public://` belongs to Network.

A Round is one firing of one Probe, since each Probe has its own interval.

## Display options

Every Probe has:
- `label`;
- `graph`: drawn in the Panel;
- `meter`: drawn on the Taskbar Strip or as a Tray Icon.

Both default per scheme, so a new config looks as it does today.

## Settled in grilling, round 3

- **Upgrade:** the config resets as well as History. Old rows are not converted.
- **Canonical URL:** lowercase scheme and network host, RFC 5952 IPv6 in brackets, default ports dropped, an empty `https` path becomes `/`, default parameters dropped and the rest sorted. `vectors/probe-url/normalize.json` holds the cases.
- **Family by role:** a Diagnostics member's family is fixed by its role; its host can change.
- **Absent `via`:** when Diagnostics' `via` names an adapter that isn't there, the Verdict is Offline "{adapter} not connected".
- **Diagnostics off:** the Verdict line reads "Diagnostics off" and the Menu Icon draws uncolored.
- **iOS:** no local Probes. iOS records that as a departure in its ADR 0014 and skips the local vectors by name.
- **Rollout:** this release, then Windows, then the Swift kit, macOS and iOS.

## Decided while writing the rules

These were not put to the owner; each is the smallest rule that kept a vector meaningful.

- **Rule 6 compares hosts.** Fixed roles put ICMP and HTTPS on one host, so "1.1.1.1 losing 40%, 1.1.1.1 fine" became possible. `{good}` must have another host; otherwise rule 6 doesn't fire (`vectors/verdict/remote-same-host.json`).
- **Headlines name hosts.** `{target}`, `{bad}`, `{good}` and the DNS rule's "{host} answers fine" are the member's URL host, not its label. [ADR 0006](adr/0006-headlines-name-urls-and-cpu-reports-busy.md) changed them to the URL.
- **Internet roles** are the ICMP and HTTPS members. Hop Trace and Public Address members feed the Panel only, as before.
- **Verdict vectors** became the `diagnostics` input shape. Extra hosts the old vectors carried (8.8.8.8, 9.9.9.9, 2620:fe::fe) were dropped, except where a vector needs a second host: `remote-loss` points the ICMP member at 8.8.8.8, `isp-loss-tie` points the HTTPS member at 9.9.9.9.
- **`https-failed-portal`** became `captive-portal-redirect`: the Captive-portal member's 302 alone says portal.
- **`system_interval_ms`, `primary`, `captive_portal_url` and `public_address.refresh_s`** left `defaults.json`: Probe options replace them. `readout_aggregate` stays, as the latency a Probe card shows.
