# Email

What the Email view finds out about the target's domain ([`lookups.md`](lookups.md)). Where the name typed has no MX, its zone is read instead, because `www.example.com` takes no mail itself.

## Headline

[`email-headline.json`](../vectors/lookups/email-headline.json). The first that applies:

| Level | Title | When |
|---|---|---|
| unknown | Email couldn't be checked | The MX lookup went unanswered |
| warn | No mail servers are listed | No MX, and nothing answers at the domain |
| bad | No mail server is answering | |
| bad | Some senders can't deliver | An enforced MTA-STS policy leaves a server out |
| warn | The sending server's certificate isn't trusted, or doesn't encrypt | |
| warn | SPF is broken | A fatal problem, below |
| warn | The From address can be forged | DMARC is missing, doubled or takes no action |
| warn | One mail server isn't answering | Others are |
| warn | The sending server isn't answering | Never of a guess |
| warn | There is no SPF record | |
| unknown | Some of it couldn't be read | SPF or DMARC went unanswered |
| warn | Part of the SPF record is ignored | |
| warn | The brand logo won't show | The domain asks for one, and something stops it |
| fine | Takes no email, on purpose | `MX 0 .` |
| fine, unknown | Email is set up well, or The records are in order | This network blocks port 25: the first where sending works |
| fine | Email is set up well | |

## Receiving

- **Route** ([`mail-route.json`](../vectors/lookups/mail-route.json)): MX records by preference, then name. None means the domain's own address ([RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) section 5.1); `MX 0 .` that it takes none ([RFC 7505](https://www.rfc-editor.org/rfc/rfc7505.html)).
- Each server is tried on port 25, the only port mail between servers uses, as far as its reply to EHLO ([`smtp-reply.json`](../vectors/lookups/smtp-reply.json)): `220` greets, any other reply turns this network away and still counts as answering.
- **Reach** ([`mail-reach.json`](../vectors/lookups/mail-reach.json)): many networks block port 25. When no server answers, `port_25_control` is tried, a server known to be up. If that is silent too, the network is named and not the domain.

## Sending

Where the domain's people hand in their mail is seldom the MX, and is tested over TLS on ports networks leave open, up to where a password would be sent.

- **Which server** ([`sending-servers.json`](../vectors/lookups/sending-servers.json)): what the domain publishes in SRV records, `_submissions` (465) before `_submission` (587), [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html); else what `sending_servers` says of its MX; else guesses at `smtp.`, `mail.` and the first MX, each on 465 and 587. An SRV target of `.` means that it offers none.
- **Which result** ([`sending-reading.json`](../vectors/lookups/sending-reading.json)): all are tried at once. The first in order that works is reported, else the first that answered badly, else that the first is silent. A guess that fails is "not found", never a fault.

## SPF

Held to [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208.html), read without a sender: the app assumes one that no term matches, so every lookup counts, and a term with a macro is checked for its grammar only.

- [`spf.json`](../vectors/lookups/spf.json): the record, its own includes, the lookups it costs, what becomes of others, and its problems. **Fatal**, where receivers return an error: several records, a syntax error anywhere in the record or an include's, more than 10 lookups, more than 2 that find nothing, an `mx` with more than 10 servers, an include with no usable record. **Misleading:** `ptr`, terms after `all`, a `redirect` beside `all`, an include twice, the retired SPF record type.
- [`spf-terms.json`](../vectors/lookups/spf-terms.json): the grammar of section 12.
- [`rfc7208/`](../vectors/lookups/rfc7208/): the RFC's [test suite](https://github.com/sdgathman/pyspf/blob/master/test/rfc7208-tests.yml). Read without a sender, an implementation agrees with it on which records work, are missing or are in error, except `include-at-limit`, which depends on the sender. `pass`, `fail`, `softfail` and `neutral` all mean that it works; a fatal problem is `permerror`, an unanswered lookup `temperror`. In a zone, `TIMEOUT` stands for every record type after it.
- **The servers it allows** ([`spf-senders.json`](../vectors/lookups/spf-senders.json)): every include followed, past where receivers stop, because a record over the limit is the one whose owner needs the whole list. Level by level, up to `spf_names` names. What depends on the sender is shown as written. An include that lets everyone send is warned of.

## DMARC and DKIM

- **DMARC** ([`dmarc.json`](../vectors/lookups/dmarc.json)) follows [RFC 9989](https://datatracker.ietf.org/doc/rfc9989/)'s walk up the DNS tree, at most eight names. Records that aren't alone at their name are discarded. Below the name that has it, `sp` applies before `p`. Without a valid `p` it counts as `none`.
- **DKIM** ([`dkim.json`](../vectors/lookups/dkim.json)): DNS can't list selectors, so `dkim_selectors` are tried and the person can type one. Finding none is no fault. A random selector is asked first: a domain that answers it answers every name, and those answers aren't keys. An empty `p` is a revoked key.

## Encryption between servers

- **MTA-STS** ([`mta-sts.json`](../vectors/lookups/mta-sts.json), [RFC 8461](https://www.rfc-editor.org/rfc/rfc8461.html)) and **TLS reports** ([`tls-reports.json`](../vectors/lookups/tls-reports.json), [RFC 8460](https://www.rfc-editor.org/rfc/rfc8460.html)) are optional, so neither is warned of when missing. The policy file follows no redirect, and a wildcard stands for one label.

## Brand logo

BIMI, checked as an inbox would, against [draft 15](https://datatracker.ietf.org/doc/draft-brand-indicators-for-message-identification/) and its companions for [the certificate](https://datatracker.ietf.org/doc/draft-fetch-validation-vmc-wchuang/) and [the SVG](https://datatracker.ietf.org/doc/draft-svg-tiny-ps-abrotman/). [`bimi.json`](../vectors/lookups/bimi.json), with its files in [`bimi/`](../vectors/lookups/bimi/), and [`brand-logo.json`](../vectors/lookups/brand-logo.json).

- Only the `default` selector is read, at the domain and then where DMARC was found.
- DMARC must refuse failing mail or send it to spam, for all of it and for subdomains.
- **The certificate** must lead to one of the roots in [`lookups/mark-roots.pem`](../lookups/mark-roots.pem), the issuers the [BIMI Group lists](https://bimigroup.org/vmc-issuers/), which no phone trusts of itself. It must be in date, not revoked, marked for logos, for this domain, logged, and hold the same logo, byte for byte, as the record names. No certificate is no fault.
- An expired certificate's chain is judged on its last valid day, so it isn't called untrusted too.
- Revocation lists come over plain HTTP. One counts only if its issuer signed it, and only a certificate whose chain holds gets the app to fetch one.
- **The logo** is a stranger's file: it is drawn as an image, where nothing in it can run or load.
- `blocker` is the first of DMARC's fault, the certificate's, then the logo's.
