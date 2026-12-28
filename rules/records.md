# Records

What a platform writes for people's scripts and other tools: a command line's machine-readable output, a log of results, and a History export. One shape on every platform, so a script written against one reads another's. `vectors/records/*.json` is the authority: for each case, a platform conforms when its record parses to the case's `json` and, where given, writes exactly the case's `csv` line.

These records are the interface between a platform and whatever reads its output. How a platform stores History or talks to its own processes is its own.

## Formats

- **JSON Lines** (`jsonl`): one JSON object per line, ending in `\n`. A key with no value is left out, not written as `null`. Readers ignore keys they don't know, so a later spec, or a platform, can add keys without breaking them.
- **CSV**: RFC 4180, a header row naming the columns in the order below, lines ending in `\n`. A field holding a comma, a double quote or a line break is quoted, with inner quotes doubled. An empty field means no value.
- **Numbers:** a whole number is written without a fraction (`12`, not `12.0`); any other the shortest decimal that reads back as the same f64 (`0.25`).
- **Times:** `at` and `start` are RFC 3339 in UTC, whole seconds, with a `Z`: `2026-12-14T13:00:01Z`. Results and Rows are timed in whole seconds ([`history.md`](history.md)), so nothing finer exists to write. A Result timed finer, such as a command line probing faster than once a second, writes milliseconds: `2026-12-14T13:00:01.250Z`. Readers accept both.

## Result

One per Round of a Probe ([`probe.md`](probe.md), Results): what a command line probing live prints when piped, and what its log writes.

| Key | Value |
|---|---|
| `record` | `result` |
| `at` | When the Round started |
| `probe` | The Probe's normalized URL |
| `status` | `success` or `failure` |
| `rtt_ms` | On a network success, whole milliseconds ([`probe-stats.md`](probe-stats.md)); a Result not bound for History, such as a command line's, may keep the fraction it measured |
| `reason` | On a failure: `timeout`, or the error, such as a TLS failure's |
| `details` | An object: the scheme's details, below |

`details` by scheme, each key left out when the Round has no value for it:

| Scheme | Keys |
|---|---|
| `icmp` | `reply_ttl`; on failure, `icmp_status` |
| `tcp` | `state`: `open` or `closed` |
| `dns` | `rcode` |
| `http`, `https` | `http_status`, `body_bytes`, `http_version`; `timings`, an object of phase durations in ms (`dns`, `connect`, `tls`, `first_byte`) |
| `trace` | `hops`: one object per TTL in order, each with `ttl`, and `address` and `rtt_ms` when that TTL answered ([`hop-trace.md`](hop-trace.md)) |
| `public` | `state`, `address`, `asn` ([`public-address.md`](public-address.md)) |
| `cpu` | `busy` |
| `memory` | `pressure`, `commit` (%), `page_ins` (bytes/s) |
| `disk` | `disks`: one object per disk, with `id`, `busy`, `response_ms` |
| `net` | `down`, `up`, `errors`, `discards` |

A platform may add its own keys to `details`, such as the address it resolved or TLS timings; readers ignore what they don't know.

**A Probe that sends nothing** records nothing in History and counts as no loss ([`probe-stats.md`](probe-stats.md)). Its record says why, so a log explains its gaps:

| Key | Value |
|---|---|
| `record` | `skipped` |
| `at` | When the Round would have started |
| `probe` | The Probe's normalized URL |
| `reason` | `denied` (the OS refused, such as Local Network Privacy), `unresolved` (its name or `gateway` didn't resolve), or `no_route` (its Link has no route for its family, or its `via` adapter is not up) |

CSV columns: `record`, `at`, `probe`, `status`, `rtt_ms`, `reason`, `details`. The `details` field is the object as compact JSON, keys sorted, numbers written as above.

## Verdict

The Verdict shown ([`verdict.md`](verdict.md), after Settling), as one object: what a status command prints with `--json`, one line per refresh when it repeats.

| Key | Value |
|---|---|
| `record` | `verdict` |
| `at` | When it was judged |
| `findings` | The Findings in order, each with `rule` (its id; left out for All clear), `domain`, `severity` (`Ok`, `Warn` or `Crit`) and `headline`, as in the vectors |

With Diagnostics off there is no Verdict: `findings` is empty. A status command may print more beside the Verdict; this record is the part every platform shares.

## Export Row

One per Row of an Archive ([`history.md`](history.md), Archives; [`graph-aggregate.md`](graph-aggregate.md)): what a History export writes.

| Key | Value |
|---|---|
| `record` | `row` |
| `key` | The History key, `<url>#<series>` |
| `interface` | The Link's interface, as the platform names it |
| `gateway` | The Link's Gateway address, when it has one |
| `archive` | `A1`, `A2` or `A3` |
| `start` | The step's start, `m` |
| `step_s` | The Archive's step |
| `n`, `lost`, `sum`, `min`, `max` | The Row's fields; `lost` only for network Probes. `min` and `max` are in the series' unit, as are the aggregates below |
| `loss` | `lost / (n + lost)`, network Probes only |
| `avg`, `p50`, `p95`, `p99` | As [`graph-aggregate.md`](graph-aggregate.md) computes them |

`min`, `max`, `avg` and the percentiles are left out when `n` is 0: a Row of only losses has no values.

Rows come in `key`, `interface`, `gateway`, `archive`, `start` order. CSV columns: the keys above in that order, `record` first.

## Mode records

What a command line's Modes print with `--json`: [`cli.md`](cli.md), "Records".
