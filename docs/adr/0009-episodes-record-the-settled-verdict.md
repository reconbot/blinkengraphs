# Episodes record the settled Verdict

The Verdict says what is wrong now. Nothing said what went wrong while nobody was looking, so a fault that cleared before the Panel opened left no trace. Each platform could keep its own log, but then a Windows list and an iOS list would disagree about the same outage.

Episodes are derived from the Verdict shown, after Settling, one per rule's stretch in it ([`rules/episodes.md`](../../rules/episodes.md)):

- **From the settled Verdict, not the rules.** Settling already turns flicker into one stretch, so a blip makes no Episode and a fault that flaps reads as one.
- **Worst severity, and the headline it first had.** That is what someone reading the list later wants: how bad it got. Taking the first headline at that severity keeps it deterministic.
- **Warnings count; `resuming` doesn't.** Paging or a saturated upload is worth knowing about afterwards, and resuming is not a fault.
- **Kept as long as A3 keeps a day,** so the list reaches as far back as the All graph.

## Considered options

- **Each platform logs Findings its own way.** Rejected: the platforms would list different events for the same outage.
- **Episodes from the rules' raw Findings.** Rejected: every blip Settling hides would show up as an event.
