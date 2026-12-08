# Public Address

The Public Address is a Probe per IP version, `public://ip4` and `public://ip6` ([`probe.md`](probe.md)), found two independent ways inside each Round. The lookup hosts are `defaults.json` `public_address`; the interval is the Probe's (300 s in Diagnostics). A Round succeeds when the reading below is anything but `none`, and fails otherwise. `vectors/public-address/*.json` is the authority for reading the answers: for each vector's `input`, an implementation produces the `expected` reading.

## Two lookups

| Lookup | How | Answer |
|---|---|---|
| DNS | TXT query for `whoami.cloudflare.com` sent straight to `ns3.cloudflare.com` over UDP | TXT records `remote_ip: <address>`, `asn: <number>`, `country_code: <code>` ([1.1.1.1 troubleshooting](https://developers.cloudflare.com/1.1.1.1/troubleshooting/)) |
| HTTPS | GET `https_url_ipv4` (`https://ipv4.icanhazip.com`) or `https_url_ipv6` (`https://ipv6.icanhazip.com`) | The address alone, then a newline |

Each runs twice, once per IP version. The DNS lookup sends to that version's address of `dns_server`. The HTTPS lookup fetches that version's URL; each URL's host has addresses of one version only (A for `ipv4`, AAAA for `ipv6`), so DNS picks the version and no platform pins the address family.

## Parsing

- **DNS:** the TXT strings of the answer. `remote_ip: <address>` gives the address, `asn: <number>` the ASN; other strings are ignored.
- **HTTPS:** the body, trimmed of whitespace.

An answer that isn't a valid IPv4 or IPv6 address counts as no answer. Addresses compare as addresses, not text: `2001:db8::1` equals `2001:0db8:0:0:0:0:0:1`.

## Reading the answers

Per IP version, with the inputs `family` (`ipv4` or `ipv6`), `dns_txt` (the TXT strings, or null when the lookup failed) and `https_body` (or null), the reading is one `state`:

| State | When | Fields |
|---|---|---|
| `none` | Neither lookup answered | |
| `nat64` | `family` is `ipv6` and an answer is an IPv4 address | `address`: that IPv4 address |
| `agree` | Both answered with the same address | `address`, `asn` when DNS gave one |
| `differ` | Both answered, with different addresses | `dns`, `https`, `asn` when DNS gave one |
| `single` | Only one answered | `address`, `source` (`dns` or `https`), `asn` when DNS gave one |

States are checked in this order. Addresses in the output are written in their canonical text form ([RFC 5952](https://www.rfc-editor.org/rfc/rfc5952) for IPv6).

| State | Shown as |
|---|---|
| `agree` | The Public Address, with the ASN |
| `differ` | Both addresses, flagged: DNS and HTTPS leave by different paths. Causes: the network intercepts DNS, a split-tunnel VPN or proxy, or a carrier NAT pool that maps UDP and TCP to different addresses (harmless) |
| `nat64` | "IPv6-only network with NAT64" |
| `none` | "No IPv6 internet" or "No IPv4 internet" |
| `single` | The address, marked single-source |

None of these feed the Verdict: a DNS/HTTPS mismatch has a harmless carrier cause, so it is shown, not judged.

A Round also runs on start and when the Link changes.

## Evidence

A hosted macOS runner (`reconbot/blinkengraphs-ios`, Network diagnostics run 44975922516, 2026-11-22):

- Over IPv4, both lookups answered, in the formats above. The HTTPS lookup was then `checkip.amazonaws.com`, whose body format icanhazip shares.
- Forced to IPv6, both answered with an IPv4 address. An earlier run could not reach Cloudflare's native IPv6 resolver, so the runner is likely an IPv6-only network with NAT64 (moderate confidence). Native IPv6 is untested, including the icanhazip IPv6 body.

`https://1.1.1.1/cdn-cgi/trace` also returns an `ip` line, but Cloudflare documents only its `colo` key, so it was dropped.

## Risk

Cloudflare documents `whoami.cloudflare.com` as a troubleshooting command, and runs icanhazip ([since 2021](https://major.io/p/a-new-future-for-icanhazip/)) without published terms or rate limits. Either can change, which the second lookup covers: a response that doesn't parse is "unknown", never a Verdict input. Both lookups are now Cloudflare: independent in path (UDP to an authoritative server, TLS to an edge), not in operator.

`checkip.amazonaws.com` was the HTTPS lookup until it proved to have no AAAA record, so it never answered over native IPv6. Candidates and DNS checks: `docs/public-address-ipv6.md`.
