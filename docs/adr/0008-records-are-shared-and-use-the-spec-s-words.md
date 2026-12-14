# Records are shared, and use the spec's words

Only the Windows app had a command line, and its output (`status --json`, `probe --log`, `export`) was its own: `type`/`result`/`target` where the spec says `status` and Probe, lowercase severities, timestamps in milliseconds where results are whole seconds. A second command line or a script moving between platforms would have inherited Windows' inventions. `rules/records.md` now defines three records every platform writes the same way, in JSON Lines and CSV: a Probe's result (and a `skipped` record for a Probe that sent nothing), the Verdict, and an exported Row. They use the spec's words; Windows' output changes to match.

The command lines themselves (their names, flags and human-readable output) stay each platform's own: what crosses between platforms and tools is the records, not the commands.

## Considered options

- **Adopt Windows' fields as they are.** Rejected: the records would describe results in different words than the rules do, and every future platform would learn both.
- **Wait for a second command line.** Rejected by the owner: exports already leave the app, and changing a format later breaks more scripts than changing it now.
- **Specify the whole status snapshot.** Rejected: beyond the Verdict it holds Surface readouts that only Windows has.

## Consequences

- Scripts reading Windows' current output break once; its release notes say so.
- A Probe that sends nothing gets a `skipped` record with its reason, though History still records nothing and it is not loss.
- Platforms may add keys inside `details`; readers ignore keys they don't know.

The owner chose the spec's words, the three records, and recording skipped Rounds.
