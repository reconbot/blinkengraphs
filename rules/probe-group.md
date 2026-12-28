# Probe Group

A Probe Group is a name, an on/off switch, a default interval and a list of Probes ([`probe.md`](probe.md)), each with its options. Every config has Diagnostics, built in, and the user's own groups. `defaults.json` `diagnostics` and `probe_groups` hold the defaults; the one user group, "Default", starts empty.

## User groups

Users add, remove and reorder Probes in their own groups. A group lists a URL once: an editor refuses a URL already in the group, naming its row, and loading a config keeps the first of any repeats.

## Diagnostics

Diagnostics is the group the Verdict reads ([`verdict.md`](verdict.md)). Its members are fixed, one per role: they can't be added or removed, and each can be switched off. A member's host, parameters and options can be changed, except its family, which its role fixes. Platforms keep members in the table's order, which Verdict ties follow.

| Role | Default URL | Family |
|---|---|---|
| `gateway` | `icmp://gateway` | auto |
| `icmp-ip4` | `icmp://1.1.1.1` | IPv4 |
| `icmp-ip6` | `icmp://[2606:4700:4700::1111]` | IPv6 |
| `https-ip4` | `https://1.1.1.1/` | IPv4 |
| `https-ip6` | `https://[2606:4700:4700::1111]/` | IPv6 |
| `trace-ip4` | `trace://1.1.1.1` | IPv4 |
| `trace-ip6` | `trace://[2606:4700:4700::1111]` | IPv6 |
| `system-dns` | `dns://system` | auto |
| `direct-dns` | `dns://1.1.1.1` | auto |
| `captive-portal` | `http://cp.cloudflare.com/generate_204` | auto |
| `public-ip4` | `public://ip4` | IPv4 |
| `public-ip6` | `public://ip6` | IPv6 |
| `cpu` | `cpu://` | |
| `memory` | `memory://` | |
| `disk` | `disk://all` | |
| `net` | `net://auto` | |

Where a fixed-family member's host is a name, its URL carries that `family`; an IP literal must be of that family.

**`via`.** Diagnostics has one `via` for all its network members, because the Verdict judges one Link. It is the Followed Adapter: `auto` follows the default route, an adapter name pins it. Each member runs as its URL with that `via`, and `net://auto` follows it too.

**Off.** Turning Diagnostics off stops every member, and there is no Verdict. The Verdict line reads "Diagnostics off", and anything colored by the Verdict draws uncolored.

**In a Check-up App** the person edits no groups. The Chosen Target's checks are the one user group, and Reference Hosts stand in for the Internet members' URLs ([`target.md`](target.md)).

## Shared Probes

One URL with one `via` is one measurement and one History series, whichever groups list it. Each group shows it with its own options. It runs at the shortest interval among the groups that list it and are on, with that interval's timeout.
