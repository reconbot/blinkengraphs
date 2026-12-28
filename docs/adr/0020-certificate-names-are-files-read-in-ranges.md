# Certificate names are files read in ranges

The owner wants a domain's hostnames, from public certificates, in every app that looks up domains.

The names are in files that every platform reads the same way ([`rules/certificate-names.md`](../../rules/certificate-names.md)). It is the first server of ours that the apps contact, so each app's privacy policy names it.

- **Files and not a service.** A search is a few range requests a cache can answer, there is nothing to keep running, and the server isn't told the domain.
- **The format is in the spec, and the reader is each platform's**, as with the other lookups ([ADR 0016](0016-lookups-and-their-tables-are-shared.md)). The vectors are whole files, because the mistakes are at the edges of blocks and pages. The largest has 1,052,011 names, enough for a second page, in 129 KB.
- **How it is shown is each app's.** The rule says only what mustn't be misread.
- **Our own format.** Parquet, Arrow, ORC, Avro and SQLite were measured. The files came out larger, or took more requests to search.
