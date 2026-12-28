# The command line

A computer's `blinken` command asks about one Chosen Target the way a phone does: a **mode**, then a target. `blinken email example.com` finds what the phone's Email view finds. It is the same on Windows, macOS and Linux. The program has this one name ([ADR 0023](../docs/adr/0023-the-command-is-blinken.md)); the product, its packages and its downloads are blinkengraphs.

It is a utility that stands alone ([ADR 0019](../docs/adr/0019-the-command-line-stands-alone.md)). It never talks to an app, and reads or writes no app's settings or History; it has no settings file of its own either, so what a command does is all in its words. It is one file with the spec's defaults inside, downloaded by itself or put on the PATH by a desktop app's installer, and runs beside any version of the app. It doesn't update itself: whatever installed it does.

```
blinken <mode> [target] [options]
```

| Mode | Answers | Without a target |
|---|---|---|
| `check` | Is it my network or the target? The phone's Connection view | The first preset |
| `ping` | How long pings take, live | The first preset |
| `trace` | Which routers are on the way, live | The first preset |
| `domain` | Who runs it, and is the domain in order? ([`domain.md`](domain.md)) | Usage error |
| `email` | Does its email work? ([`email.md`](email.md)) | Usage error |
| `services` | What does it run? ([`services.md`](services.md)) | Usage error |
| `speed` | Is the connection fast enough? ([`speed-test.md`](speed-test.md)) | Takes none |

Besides the Modes:

| Command | Does |
|---|---|
| `probe [URL ...]` | A live graph and hop table of any number of network Probes, each given as its URL ([`probe.md`](probe.md)); a bare host or `gateway` is ICMP. Without one: the Gateway, the first preset, and a trace to it |
| `help [command]`, `version` | The Modes first, then the rest; or one command's own options, as `--help` after it does |

A platform may add a command for finding its own faults, listed last. A word that used to be a command, such as `status`, is an error that names what replaced it.

## Arguments

[`args.json`](../vectors/cli/args.json) and [`commands.json`](../vectors/cli/commands.json) in `vectors/cli/` are the authority: the words after `blinken` give the mode, target and options, or a usage error where `expected` is `null`.

- **The target** is read as [`target.md`](target.md) reads what a person types, so a pasted link works, and so does a preset's name in one word (`cloudflare`, `google`). `gateway` is My router. One target at a time.
- **No mode:** a first word that is no command and holds a `.` or a `:` is a target to `check`: `blinken example.com`. Any other unknown word is an error, so a mistyped command never turns into a lookup.
- **Words and options come in any order** after the mode, and an option's value is the next word or follows `=`. An option that a command doesn't take, or a value it can't read, is an error, never ignored.
- **`domain` and `email` refuse `gateway`:** they need a name or an address.

| Option | Commands | Effect |
|---|---|---|
| `--json` | All but `help` and `version` | The records below, one per line |
| `-4`, `-6` | `check`, `ping`, `trace` | That IP version only. Both together is an error |
| `--via ADAPTER` | `check`, `ping`, `trace` | Goes out on that adapter. The others leave by the default route ([`lookups.md`](lookups.md)) |
| `--every S` | `check` | Goes on measuring, and prints again every `S` seconds until Ctrl+C |
| `--every S` | `ping`, `trace`, `probe` | The time between rounds, 0.2 s or more; 1 without it |
| `--count N` | `ping`, `trace`, `probe` | Stops after `N` rounds and prints a report |
| `--plain` | `ping`, `trace`, `probe` | Lines in place of the live view |
| `--view graph`, `hops` or `both` | `probe` | What the live view and the report hold |
| `--log FILE` | `ping`, `trace`, `probe` | Appends each round's Result records to the file, as CSV where its name ends in `.csv`, else JSON Lines |
| `--selector NAME` | `email` | Tries this DKIM selector too |
| `--fail-on LEVEL` | `check`, `domain`, `email`, `services` | `warn` or `bad`: exit 3 when the outcome is that or worse |

## What each does

- **`check`** measures the target's checks and traces beside Diagnostics' network members ([`target.md`](target.md)), then prints what the Network View shows, in its order ([`network-view.md`](network-view.md)), without the graphs and the speed test. While no Finding shows and nothing has answered, its headline is `unknown`: "No answer from {name}", or "No address found for {name}" where no check has one. It measures for at least 8 s, because a fault shows only after `sustain_s`. It goes on up to 20 s while a rule is firing that isn't shown yet, or a check hasn't answered. CPU, memory and disk aren't its business.
- **`ping`** and **`trace`** are the `probe` view given the target's Probes: its `ping` checks, with the `port` check where a port was typed without `http` or `https`; or its traces. Piped, they print Result records ([`records.md`](records.md)), as `probe` does. In a report, a Probe that sent nothing has a dash for its loss, not 0%, and it says why wherever a result would stand: "this network has no IPv6", say.
- **`domain`, `email` and `services`** look everything up, then print it once: the headline and its note first, then each part in the order of its rule file, in the words the phone uses.
- **`domain`** has two headlines before those of its rule: bad, "The domain doesn't exist", where DNS knows no domain the name is in; and unknown, "The domain couldn't be checked", where that lookup went unanswered.
- **`domain` and `email` of an address**, or of a name on the person's own network, look up what one has: who holds it and its certificate, or whether it runs a mail server. No mail server there is `unknown` and not a fault, since most addresses have none. Each ends by saying what needs a domain.
- **`services`** is started by typing it, so it has no button to warn on. It prints on standard error that connecting to many ports can look like an attack, and to check only a host you may test.
- **`speed`** prints both rates, the grade, and the router's ping before and during.

## Output

- **Standard output holds the answer** and nothing else. Progress and warnings go to standard error, progress only where that is a terminal.
- **Color** only on a terminal, and never with [`NO_COLOR`](https://no-color.org) set. A level is always a word too.
- **What a stranger wrote is made fit to draw** before it is printed or put in a record ([`lookups.md`](lookups.md), "A stranger writes the replies"). In a terminal, an escape sequence left in a TXT record could rewrite the screen.

| Exit | When |
|---|---|
| 0 | It finished, whatever it found |
| 1 | It couldn't: no network connection, or `speed` gave no result |
| 2 | Usage error |
| 3 | `--fail-on` was met. A headline's level counts, or a Finding's severity with Crit as `bad`. `unknown` never meets it, since silence isn't a fault |

## Records

With `--json`, one record per answer, under the [`records.md`](records.md) formats; [`vectors/cli/records.json`](../vectors/cli/records.json) has examples. Each has `record`, the mode's name; `at`, when it was answered; and, except for `speed`, `target`, the text that reads as the same target.

| Record | Other keys |
|---|---|
| `check` | `shows` ([`target.md`](target.md), "The network first"); `findings`, as in a Verdict record: the network's, or the target's own fault alone, or none while waiting; `checks`, one per Target Check, with `label`, `probe`, and `loss` (0 to 1) and `rtt_ms` once measured, else `waiting` true, or `reason` when it sent nothing |
| `domain`, `email`, `services` | `headline`, with `level`, `title` and `note`; then the parts below |
| `speed` | `down_mbps`, `up_mbps`, `grade`, `router_ms` and `router_busy_ms` |

A part is named for the vector file that tests it, with `_` for `-`, and holds what that file's `expected` does. So a script reads the shape the vectors define, and nothing is defined twice. A part that wasn't looked up is left out; one that got no answer says `"reading": "unanswered"`, or `unanswered` where the part is a word. Of the parts:

- **`domain`:** `zone`, `registration`, `registration_contacts`, `registry_mismatch`, `servers`, `dnssec`, `spread`, `certificate`, `web_host`, `dns_host`, `mail_host`, `network_owner`, `verified`, `built_with`, `records`, `certificate_names`. `registration` has the shape of `registration-whois.json` whichever service answered. `servers` has a `host` and an `outcome` each: `answered`, `wrong-reply` or `silent`. `certificate` adds `subject`, `issuer`, `starts` and `expires`. `records` has one object per record, with `name`, `type` and `value`. `certificate_names` has the `names` read, each with `name`, `organization`, `issuer`, `created` and `expires`, or `name` and `seen` for one without its certificate, and `more`, whether there are others. The first 50 are printed, with how many were read.
- **`email`:** `mail_route`, `mail_reach`, `sending`, `spf`, `spf_senders`, `dmarc`, `dkim`, `mta_sts`, `tls_reports`, `bimi`. `sending` has the shape of `sending-reading.json`.
- **`services`:** `services`, one per port tried, with `port` and `state` (`open`, `closed`, `no-answer` or `denied`), and for an open one what `services.json` expects of it.
