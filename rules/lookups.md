# Lookups

What a Check-up App on a phone or tablet, and a computer's command line ([`cli.md`](cli.md)), look up about the Chosen Target's name or address, beside measuring it: who runs it ([`domain.md`](domain.md)), whether its email works ([`email.md`](email.md)) and what else it serves ([`services.md`](services.md)). A TV looks up only the provider's name, and a Monitor App's own screen nothing.

The tables are in [`lookups/`](../lookups/); how long and how far each question goes is in [`lookups/checks.json`](../lookups/checks.json). The vectors are in [`vectors/lookups/`](../vectors/lookups/), named in the sections they test.

## Views

The target box stands above four views: **Connection**, the rest of the Network View ([`network-view.md`](network-view.md)), then **Domain**, **Email** and **Services**. All four are about the same target.

- A view looks things up when it is first opened for a target, and again when the person pulls it down. Services waits for a button.
- Each opens with one line, its **headline**: a level (`fine`, `unknown`, `warn` or `bad`), a title and a note. Each rule file lists its headlines in order, and the first that applies is shown.
- Lookups take no part in the Verdict or the Answer.
- They leave by the default route, whatever connection the options name.

| Target | Domain | Email | Services |
|---|---|---|---|
| A name | All of it, for the domain the name is in; the certificate and own records are the name's | All of it | Yes |
| A public address | Its network, reverse name and certificate | Whether it takes mail on port 25 | Yes |
| A name or address on the person's own network | Reverse name and certificate | Whether it takes mail on port 25 | Yes |
| My router | Asks for a name | Asks for a name | Yes, at the Gateway's address |

## Silence isn't absence

Every question has three outcomes: records, **none**, or **unanswered**. A network that drops questions must never read as a domain without SPF, so unanswered is shown as such, at level `unknown`, and only an answer counts as none.

## Names

Names are compared in lower case without a closing dot. A question goes to the system's resolver with the root dot, so the network's search domains stay out of it.

**The domain of a name** ([`zone.json`](../vectors/lookups/zone.json)) is the nearest name at or above it that is a DNS zone: ask for the SOA of the name, then of each name above, stopping before the top-level domain. An SOA counts only when it is of the name asked, because an alias answers with its destination's. Silence ends the search as unanswered.

**The domain above a name** ([`domain-above.json`](../vectors/lookups/domain-above.json)) is the domain of the name without its first label, found the same way, so a subdomain that is a zone of its own still has one. There is none where that is a registry's ending: `co`, `com`, `net`, `org`, `ac` or `gov` before a two-letter one. An unanswered search counts as none here, since it only withholds a button.

**TXT sets are read whole** ([`whole-texts.json`](../vectors/lookups/whole-texts.json)). A resolver on the way may cut a long set to one datagram without marking it cut, or drop it. So a TXT question also goes over TCP to two of the closest zone's name servers, and their set replaces the resolver's when it holds everything the resolver's does. Otherwise the resolver's stands: a network can answer for a domain itself. Once the servers have answered, the resolver gets one second more. Names that hold one record (`_dmarc.`, `_mta-sts.`, `_smtp._tls.` and any `._domainkey.`) go to the resolver alone.

## A stranger writes the replies

Whoever runs the target writes its records, headers, policies, certificates and greetings. None of them may stop the app, stall it, fill its memory or mislead the reader.

- **Everything has a size and a time**, in `limits` and `timeouts_ms`. A list of servers is cut at `servers`, because each is a connection of its own.
- **Text is made fit to draw** ([`text.json`](../vectors/lookups/text.json)), counted in Unicode scalars. Control characters and line and paragraph separators become spaces, except line breaks up to the lines allowed. Format, private-use and unassigned characters go, which takes the direction overrides and zero-width ones with them. A fifth combining mark in a row goes. What is longer than the limit ends in "…". A `line` folds runs of spaces and holds 100.
- **What a person copies is what is drawn.**
- **Web replies are read by the app** where the platform's client has no limit on headers ([`web-reply.json`](../vectors/lookups/web-reply.json)): HTTP/1.1, `limits.http_overhead_bytes` for headers and chunk lines together, and a body past its limit is kept up to there and marked cut.
- **Every reader is fuzzed.**
