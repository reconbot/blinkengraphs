# The Verdict settles: Findings sustain before showing and hold after clearing

Local rules read the last 1 s sample, so one spike of paging flashed "Paging heavily" into the headline; network rules read a 30 s window, where two lost Rounds already cross 5%. The Verdict changed with every blip. Now a rule's Finding shows only after it has fired for `sustain_s` (5 s) and stays, with its last text, until it has not fired for `hold_s` (15 s), for every rule, network included. Offline, Captive Portal and Resuming show at once, because each reports a state of the network rather than a rate a blip can push past a threshold; a showing one drops the network Findings held from before.

Settling is its own step after the rules, keyed by a rule id, so the rules stay a pure judgment of one moment and their vectors are unchanged; `vectors/verdict-settling/` covers the step with timed sequences.

## Considered options

- **Settle from History, with no state**: the Verdict input would carry each member's recent samples and a rule would fire if its condition held long enough. Rejected: every rule would need a time series in its input, and each vector would grow by minutes of samples.
- **Average the local rules over the stats window**: fixes paging and CPU but not network blips.
- **A minimum count of failed Rounds for loss**: fixes loss only.

The owner chose sustain and hold for every rule, 5 s and 15 s, and that a held Finding keeps its last numbers.

Amended 2026-12-14 (spec 13.0.0): a review found gaps. Rule 1 also stops DNS, so it drops a held DNS Finding; a blocker that is only held drops when a rule it stops fires, so "No network connection" never shows beside the network's own Findings; a Pause or Diagnostics off resets Settling; the rules run once per Diagnostics interval on a clock that only moves forward. The owner chose ending the hold early and a full reset at a Pause.

Amended by [ADR 0011](0011-the-verdict-is-a-state-machine.md): Offline and Resuming are states, not rules, and are no longer held.
