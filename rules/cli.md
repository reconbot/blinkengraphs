# The command line

A computer's `blinkengraphs` command asks about one Chosen Target the way a phone does: a **mode**, then a target. `blinkengraphs email example.com` finds what the phone's Email view finds. The Modes are the same on Windows, macOS and Linux, need no running app, and write nothing to History or settings.

```
blinkengraphs <mode> [target] [options]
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

A platform's other commands, such as `status` and `probe`, stay as they are. `status` is about the computer, `probe` about Probes given as URLs, and a Mode about one target.

## Arguments

[`vectors/cli/args.json`](../vectors/cli/args.json) is the authority: the words after `blinkengraphs` give the mode, target and options, or a usage error where `expected` is `null`.

- **The target** is read as [`target.md`](target.md) reads what a person types, so a pasted link works, and so does a preset's name in one word (`cloudflare`, `google`). `gateway` is My router. One target at a time.
- **No mode:** a first word that is no command and holds a `.` or a `:` is a target to `check`: `blinkengraphs example.com`. Any other unknown word is an error, so a mistyped command never turns into a lookup.
- **Words and options come in any order** after the mode, and an option's value is the next word or follows `=`. An option that a mode doesn't take is an error, never ignored.
- **`domain` and `email` refuse `gateway`:** they need a name or an address.

| Option | Modes | Effect |
|---|---|---|
| `--json` | All | The records below, one per line |
| `-4`, `-6` | `check`, `ping`, `trace` | That IP version only. Both together is an error |
| `--via ADAPTER` | `check`, `ping`, `trace` | Goes out on that adapter. The others leave by the default route ([`lookups.md`](lookups.md)) |
| `--every S` | `check` | Goes on measuring, and prints again every `S` seconds until Ctrl+C |
| `--count N` | `ping`, `trace` | Stops after `N` rounds and prints a report |
| `--plain` | `ping`, `trace` | Lines in place of the live view |
| `--selector NAME` | `email` | Tries this DKIM selector too |
| `--fail-on LEVEL` | `check`, `domain`, `email`, `services` | `warn` or `bad`: exit 3 when the outcome is that or worse |

## What each does

- **`check`** measures the target's checks and traces beside Diagnostics' network members ([`target.md`](target.md)), then prints what the Network View shows, in its order ([`network-view.md`](network-view.md)), without the graphs and the speed test. It measures for at least 8 s, because a fault shows only after `sustain_s`. It goes on up to 20 s while a rule is firing that isn't shown yet, or a check hasn't answered. A background app's own Verdict isn't used: it may be on another Link.
- **`ping`** and **`trace`** are the platform's `probe` view given the target's Probes: its `ping` checks, with the `port` check where a port was typed without `http` or `https`; or its traces. Piped, they print Result records ([`records.md`](records.md)), as `probe` does.
- **`domain`, `email` and `services`** look everything up, then print it once: the headline and its note first, then each part in the order of its rule file, in the words the phone uses.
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

- **`domain`:** `zone`, `registration`, `registry_mismatch`, `servers`, `dnssec`, `spread`, `certificate`, `web_host`, `dns_host`, `mail_host`, `network_owner`, `verified`, `built_with`, `records`. `registration` has the shape of `registration-whois.json` whichever service answered. `servers` has a `host` and an `outcome` each: `answered`, `wrong-reply` or `silent`. `certificate` adds `subject`, `issuer`, `starts` and `expires`. `records` has one object per record, with `name`, `type` and `value`.
- **`email`:** `mail_route`, `mail_reach`, `sending`, `spf`, `spf_senders`, `dmarc`, `dkim`, `mta_sts`, `tls_reports`, `bimi`. `sending` has the shape of `sending-reading.json`.
- **`services`:** `services`, one per port tried, with `port` and `state` (`open`, `closed`, `no-answer` or `denied`), and for an open one what `services.json` expects of it.
