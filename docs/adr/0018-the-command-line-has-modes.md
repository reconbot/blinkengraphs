# The command line asks about a target, in modes

The phone answers about one target, in views: Connection, Domain, Email, Services. The owner wants the command line to do the same. So far each platform's command line had what its app needed, in its own repo's ADRs, and only the records it writes were shared.

So `rules/cli.md` gives every computer's `blinkengraphs` the same seven Modes, each taking a Chosen Target. What they find is the Check-up Apps' rules unchanged ([ADR 0014](0014-check-up-apps-share-rules.md), [ADR 0016](0016-lookups-and-their-tables-are-shared.md)).

- **The word comes first, then the target,** as in `git` or `gh`: `email example.com`. A bare target is a `check`, because that is what the phone opens on.
- **`ping` returns.** Windows dropped it for `probe` because it had a target syntax of its own beside the Probe URL ([win ADR 0040](https://github.com/reconbot/blinkengraphs-win/blob/main/docs/adr/0040-probe-replaces-ping.md)). It now takes a Chosen Target, the syntax of every Mode, and `probe` stays for URLs.
- **Every existing command keeps its name and output,** so no script breaks.
- **`check` measures for itself** where a background app is running too. The app may be on another Link and doesn't measure the target.
- **A record's parts are the vectors' shapes.** A second schema for some 25 lookups would drift from the first.
- **Finding a fault exits 0** unless `--fail-on` asks otherwise. A script that only wants the report shouldn't see a failure, and `status` has always exited 0.

## Considered options

- **Options in place of modes** (`blinkengraphs example.com --email`). Rejected: each option would need rules for how it combines with the others, and each Mode prints something different.
- **One command that prints everything.** Rejected: it would try forty ports on a host nobody asked to have tried, and take as long as its slowest lookup.
- **Leave it to each platform.** Rejected: Windows, Mac and Linux would drift, and the Modes are the same rules.
