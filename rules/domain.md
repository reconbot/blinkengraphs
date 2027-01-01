# Domain

What the Domain view finds out about the target's domain ([`lookups.md`](lookups.md)). `host` is the name typed, and `zone` the domain it is in.

## Headline

[`domain-headline.json`](../vectors/lookups/domain-headline.json). The first that applies:

| Level | Title | When |
|---|---|---|
| bad | The registration has expired | |
| warn | The registration ends in N days, or today | Within `registration_ends_soon_days` |
| bad | DNSSEC is broken | |
| bad | The web certificate has expired, isn't valid yet, isn't trusted, or is for another name | Its fault, below |
| warn | The web certificate ends in N days, or within a day | It ends soon, below |
| warn | The registry lists other name servers | Registration and NS records differ |
| fine | The domain is working | With how many name servers answered |

Of an address ([`address-headline.json`](../vectors/lookups/address-headline.json)): an expired certificate first, then who runs it. A certificate for other names is normal there, since shared servers are named for their sites.

## Registration

- **RDAP first** ([RFC 9083](https://www.rfc-editor.org/rfc/rfc9083.html)), at the server IANA's list names for the longest matching suffix ([`registry-server.json`](../vectors/lookups/registry-server.json)). A zone can sit below the name that was registered, so a name the registry doesn't know is tried without its first label.
- **whois where the registry has no RDAP** ([RFC 3912](https://www.rfc-editor.org/rfc/rfc3912.html)). `whois.iana.org` is asked about the top-level domain alone, and names the registry's server. DENIC is asked with `-T dn ` before the name, and JPRS with `/e` after it.
- **A whois reply has no set layout**, so [`registration-whois.json`](../vectors/lookups/registration-whois.json) holds those registries use, and what each means. Fields under the heading of a contact or a registrar are theirs and not the domain's. Where only numbers say a date, the day comes before the month. `withheld` is a server that answered with nothing about the domain; `not offered`, a registry with neither service.
- **Shown:** registrar, registered, expires, status and name servers ([`registration-rdap.json`](../vectors/lookups/registration-rdap.json)). Then the contacts, where they are public.
- **Contacts** ([`registration-contacts.json`](../vectors/lookups/registration-contacts.json)): whatever is published of the registrant and the administrative, technical and billing contacts, a person's included ([ADR 0021](../docs/adr/0021-public-contacts-are-shown.md)). Name, organization, email, phone, postal address, and the `https` form some registrars give in place of an email. Faxes are left out.
  - **The registrar has them for .com and .net,** whose registry names it alone. Where the registry's reply has no contact and a `related` link of type `application/rdap+json`, that address is asked once, and read for contacts only. Its silence doesn't make the registration unanswered: the contacts say that the registrar didn't answer.
  - **A redacted value is left out,** not shown as one: an empty one, or one that says "redacted", "data protected", "not disclosed", "masking enabled", "GDPR masked" or "non-public data". So is an email that isn't one. A contact with nothing left goes too, and with none left the contacts are "Not public". A privacy service is shown under its own name.
  - **Parties with the same details are one contact** with all its roles, in the order above.
  - **From whois** only ICANN's layout is read, `Registrant Name:` and so on.

## Name servers

Each is asked directly for the zone's SOA, over UDP and twice before it counts as silent. It **answered** when the reply is authoritative and holds the zone's SOA; any other reply is "Answers, but not for this domain". Only a registration that names different servers is warned of ([`registry-mismatch.json`](../vectors/lookups/registry-mismatch.json)): a silent one may only be out of this network's reach, and the others cover for it.

**DNSSEC** ([`dnssec.json`](../vectors/lookups/dnssec.json)) is judged by the `resolvers`, which check signatures. The AD flag means signed. SERVFAIL that goes away when told not to check (the CD flag) means broken. Keys without the flag are **incomplete**: the registry has no DS record, so nobody checks.

**Public resolvers** ([`spread.json`](../vectors/lookups/spread.json)): the same `resolvers`' A, AAAA, MX and TXT sets for `host`, against those of its own name servers, asked over TCP. Only records at the name itself are compared, since where an alias leads is another zone's to say, and a difference that repeats for several types is told once. A site on a large network gives each question a few addresses from a pool, so A or AAAA sets that differ are a **pool**, not a difference, when both have more than one address and their addresses are in the same networks, by the first 24 bits of IPv4 and 48 of IPv6, about the smallest the internet routes. A difference is told short: only the values one side has and the other lacks, the first two of each and how many more. It is shown and never warned of: after a change old answers last until they expire, and some domains answer each place differently on purpose.

**Records:** the zone's A, AAAA, MX, CAA, SOA and TXT; and where `host` isn't the zone, its own CNAME, A, AAAA, MX and TXT.

## Web certificate

Read at the port of an `https` target, else 443, even where a browser would refuse it. The handshake ends there, and no request is sent. [`certificate.json`](../vectors/lookups/certificate.json):

- **Fault**, the first of: expired, not valid yet, not trusted, for another name. A chain that lacks a certificate the platform can fetch is trusted once it is fetched, as in a browser.
- **Ends soon:** less than `certificate_ends_soon.days` left, or less than that share of its `life`, whichever is shorter, because certificates now live from six days to 200.
- On the person's own network a certificate that isn't trusted, or is for another name, is usual and says so.

## Who runs this

The companies behind the domain, in one card at the top: web host, address, DNS, mail and registrar. No registry says who hosts a site, so each is told from a mark it leaves, and shows which. The marks are in [`lookups/providers.json`](../lookups/providers.json), and the first that matches in a list wins.

- **Web host** ([`web-host.json`](../vectors/lookups/web-host.json)): from the headers of one HEAD request, then the aliases, the last first because it is nearest the server. A **front**, such as a CDN, is found the same way, and by whom its address belongs to. A front with nothing behind it showing is "Hidden behind" its name, never called the host. A host whose name starts with the front's is one company, so the front goes. Where nothing else tells, whoever holds the address is **probably** the host.
- **DNS** ([`dns-host.json`](../vectors/lookups/dns-host.json)): each company once. One the table doesn't know goes by its server's domain; `co`, `com`, `net`, `org`, `ac` or `gov` before a two-letter ending counts as part of the ending.
- **Mail** ([`mail-host.json`](../vectors/lookups/mail-host.json)): the servers' owner; behind a filter, whoever `autodiscover` leads to, else probably the one of Microsoft and Google that SPF includes. **Also sends:** the other services SPF includes. `www` can be a zone of its own, so where a zone has no MX the domain above it is asked.
- **Address** ([`network-owner.json`](../vectors/lookups/network-owner.json)): the organization in the RDAP record of the network, found through IANA's lists by the longest prefix. Maintainers and people aren't named. A preset's is asked for only when the Domain view opens, so opening the app contacts no registry.
- **Verified with** ([`verified.json`](../vectors/lookups/verified.json)): the services whose tokens are in the TXT records, by how each record starts, once leading spaces are dropped and case is ignored. A token proves that someone set the service up, not that it is in use.

## Built with

What the site was made with, from its front page ([`built-with.json`](../vectors/lookups/built-with.json)). One request, whose redirects are followed; no script runs and nothing else is loaded. A site that refuses an app is reported as refusing: the app doesn't pretend to be a browser.

- **The signs** are in [`lookups/built-with.txt`](../lookups/built-with.txt), which explains its own format. What each product always brings with it is in [`lookups/built-with-parts.json`](../lookups/built-with-parts.json), and that may bring more.
- **Tags are read, not text searched**, or a page that writes about a product would match. Of an inline script or style only the first 256 characters count, and none of one that holds JSON. The addresses a script names count too, unless the script starts with `self.__next_f` or `window.__`.
- **A file on another site** makes its mark only likely. `cdn.example.com` is the same site as `www.example.com`.
- **A generator tag the table doesn't know** is shown as it names itself.
- **WordPress plugins and themes** go by their folders; one the table doesn't know goes by the folder's name.
- **Two signs are in the way names are built.** Tailwind CSS is likely from eight classes with a `sm:` to `xl:`, `hover:`, `focus:` or `dark:` before them, one of the last three among them. Vite is likely from a module `/assets/name-hash.js` with a hash of eight characters that holds a digit or a capital.
- **Of two findings of one product**, a sure one beats a likely one, and then one with a version beats one without.
- **Reading time grows only with the page's length.** A sign is plain text with at most one wildcard, which looks no more than 64 bytes ahead.

## Hostnames and service records

The names found under the zone, from public certificates and every record above, whether public DNS still has each, and the services the zone publishes: [`hostnames.md`](hostnames.md).

## The internet provider

What a person calls the network behind a Public Address, on every Check-up App ([`internet-provider.json`](../vectors/lookups/internet-provider.json)). [`lookups/internet-providers.json`](../lookups/internet-providers.json) names the common ones by AS number, because registries don't: AS701 is "Verizon Business". Any other number is asked about once over RDAP, and loses its company form, unless that is all there is. The registry gets the number and never the address. A Link keeps its provider's name while it is down.

## The target's addresses

On the Connection view ([`forward.json`](../vectors/lookups/forward.json)): the aliases followed, each address once with its reverse name, and the shortest time any of it may be kept.
