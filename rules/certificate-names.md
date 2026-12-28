# Certificate names

The hostnames at and under a domain that public certificates name, each with who issued its newest certificate, when that was created and when it expires. They can include names a domain's DNS doesn't list, such as a forgotten test server.

It is part of what an app looks up about a domain ([`domain.md`](domain.md)), and asks about the `zone`. How it is shown is each app's choice, within these:

- **A name here isn't proof that it is in use**, or that it has an address. A certificate can outlast its server.
- **An absent name isn't proof that there is none.** The list isn't complete, and a wildcard hides the names it covers.
- **A name can be known only by the day it was seen**, without its certificate. Its `created` is 0, its organization and issuer are empty, and `expires` is that day. It is shown as seen that day, never as expired. [`certificate-names-seen/`](../vectors/certificate-names-seen/search.json) searches some.
- **More** names than were read is said, and never shown as the whole number.
- A search that failed says so, and doesn't read as none.
- The names and issuers are a stranger's text ([`lookups.md`](lookups.md), "A stranger writes the replies").

## Searching

The index is files on a web server, at `certificate_names.url` in [`lookups/checks.json`](../lookups/checks.json). A file is read in ranges ([RFC 9110 section 14](https://www.rfc-editor.org/rfc/rfc9110#section-14)), and nothing else is sent. So the server never gets the domain, though the ranges tell roughly where in the alphabet it is.

1. Get `current.json`, which lists the `indexes` to search by `path`. It changes, so get it for each search; the files it names never change, and can be kept.
2. Search **every** file, since a name can be in several. Its newest certificate wins: the later `created`, then the later `expires`.
3. Open at most `certificate_names.blocks` blocks in one file. Where that leaves some out, the answer ends before the lowest separator of a block left out in any file, because a name past it could have a newer certificate there.

[`search.json`](../vectors/certificate-names/search.json) holds searches of the index in the same folder, which is laid out like the server's.

## The file

A **key** is a hostname in lower case with its labels reversed and byte 1 between them: `maps.google.com` is `com` 1 `google` 1 `maps`. Byte 1 sorts below every byte of a hostname, so a domain and all under it are one run. Labels are ASCII letters, digits, `-` and `_`; the first can be `*`.

Integers are little-endian. A **varint** has seven bits a byte, the low ones first, and the top bit on all but the last. Days count from 1970-01-01 UTC. Each part after the header is packed by itself with Brotli ([RFC 7932](https://www.rfc-editor.org/rfc/rfc7932)).

| Part | Holds |
|---|---|
| Header, 28 bytes | `CTNI`, version (2 bytes, 1), names in a block (2, 1,024), names (8), blocks (4), packed length of the issuers (4) and of the root (4) |
| Issuers | A line for each: organization, tab, name |
| Root | For each page: a separator, the page's packed length, and that of all its blocks together |
| Pages | For each of up to 1,024 blocks: a separator and the block's packed length |
| Blocks | Up to 1,024 names: every key, then a varint line number in the issuers for each, from 0, the low byte of each day created, the high byte of each, and a varint of the days each lasts |

- Lengths in the root and pages are varints. Pages follow the root, and blocks the last page, each in order without gaps. Every block and page is full but the last.
- A **separator** is the shortest start of a block's first key that sorts above the key before it. The first is empty.
- Keys and separators are written as what differs from the one before in the same part: the bytes kept (1 byte), the bytes that follow (1), and those. The first of a part keeps none.
- The names of `domain` can be in the blocks from the last whose separator is `domain` or lower, up to the last whose separator is below `domain` followed by byte 2. The same goes for pages.
- The first 65,536 bytes hold the header, issuers and root of most files, and often the pages too.

The file is a stranger's too. Every count and length is checked before it is used, a block or page that unpacks to more than 271,360 bytes is refused, and so are issuers or a root over 16 MiB, packed or not.
