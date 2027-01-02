# Hostnames

The names found at and under a domain, whether public DNS still has them, and the services it publishes. It is part of what an app looks up about a domain ([`domain.md`](domain.md)), and asks about the `zone`.

Names aren't guessed: trying a list of words takes thousands of questions at a stranger's domain.

## One list

[`hostnames.json`](../vectors/lookups/hostnames.json). Each name appears once, with everywhere it was found, in this order:

| Source | Names |
|---|---|
| `site-certificate` | Those the web server's own certificate is for, beside its subject |
| `certificate` | Public certificates ([`certificate-names.md`](certificate-names.md)) |
| `mail-server` | MX records of the zone and of `host` |
| `name-server` | The zone's NS records |
| `alias` | Where `host` leads, at each step |
| `service` | The servers of service records, below |

- **Only names at or under the zone.** A mail server at another company stays where its own record is shown.
- **Only names a host can have:** ASCII letters, digits, `-` and `_`, labels of 1 to 63 and 253 in all. The first label can be `*`.
- **Ordered from the right:** by the last label, then the one before, as the certificate index is. So a domain comes before what is under it, and `*` before the rest.
- The list waits for every source, so that no row moves while it is read. A source that failed is said, and the others are shown.
- The rules for certificate names hold here: a day a name was seen isn't an expiry, and more than were read is said.

## Whether a name is live

[`liveness.json`](../vectors/lookups/liveness.json). Public DNS is asked for the A and AAAA records of `hostnames.at_a_time` names, and of the next as the person asks for more, `hostnames.at_once` together. No connection is made to any of them.

The `resolvers` are asked and not the system's, which on a company's network can know names that the internet doesn't. Each is first asked for the zone's SOA, and one that is silent is left out, so a network that blocks them costs one wait. The first to give an answer to a question settles it.

| State | When | Shown as |
|---|---|---|
| `live` | It has an address, and made-up names don't get the same | Live |
| `no-address` | DNS has the name, without an address. An alias that leads nowhere is one | No address |
| `absent` | DNS says that there is no such name (NXDOMAIN) | Not in public DNS |
| `every-name` | It has an address that made-up names get too | Can't tell: its parent answers for every name |
| `unanswered` | No resolver answered, or not for the made-up names | Can't tell: no answer |

- **The values are shown too:** the name its CNAME record points to, and the addresses, whatever the state. Addresses are IPv4 before IPv6 and each by its number, since resolvers turn their order round. An app can draw the first few, and then says how many more there are.
- **Live is not "up".** DNS has an address; whether a server answers there wasn't asked, and the view says so.
- **Absent is no fault,** and isn't "gone": a name used only inside a company looks the same from outside. Nothing here is warned of.
- **Made-up names** tell a domain that answers for everything. `hostnames.made_up` random names of 12 letters are asked for beside each name that has an address, once for each parent. The zone itself needs none, since no wildcard covers it.
- **The same** is an address in common, or an alias to the same name. Where the made-up names' own addresses differ from each other, the domain gives each question a few from a pool, so then a network in common is enough, by the first 24 bits of IPv4 and 48 of IPv6.
- **A name that starts with `*`** is a pattern and no host. It isn't asked about.

## Service records

[`service-records.json`](../vectors/lookups/service-records.json). SRV records ([RFC 2782](https://www.rfc-editor.org/rfc/rfc2782.html)) say which server runs a service, and can't be listed, so each name in [`lookups/service-records.json`](../lookups/service-records.json) is asked for under the zone.

- Shown in the table's order: what people call the service, its name, and its servers with their ports by priority, then name.
- **A server of `.`** means that the domain says it doesn't offer the service, and is shown as that.
- **A domain that answers a made-up service** answers them all. One with the same servers as the made-up one is left out.
- The view says that only common ones are asked for, and how many questions went unanswered.
- Domain controllers in public DNS are shown like the rest. It tells more of a network than most mean to, but it is no fault in itself.
