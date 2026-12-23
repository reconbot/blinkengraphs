# The Verdict is a state machine

A phone joining Wi-Fi showed "All clear" with no result from any Probe, and "Resuming measurements" beside ten seconds of live samples. Neither was a coding slip: the rules allowed both. "All clear" meant that no rule fired, and no rule fires without data. Resuming was a rule, so Settling held it for 15 s after it stopped.

A review of the transitions found the same cause in five more places:

- A resume or launch with no result for 30 s turned All clear.
- A new Link showed All clear, or the old Link's held fault, until its first result.
- Total loss after a resume read All clear for `sustain_s` before the fault showed.
- "No network connection" was held for 15 s after the network was back.
- Before measuring started, a platform showed whatever the rules make of no input: All clear.

Now the Verdict is in one of five states ([`rules/verdict-state.md`](../../rules/verdict-state.md)): Off, Paused, Offline, Checking or Judged. The rules and Settling run inside `Judged`, and only it can say "All clear". `path_up`, `via_missing` and `since_pause_s` leave the rules' input, and Offline and Resuming leave Settling.

## Considered options

- **Two more rules, "no evidence" and "fault pending"**: a smaller change, but each rule would need to know which others it hides, which is how the two contradictions arose.
- **Hold Offline as before**: steadier on a flapping network, but it says there is no connection beside results that prove one. Offline is what the OS reports, so it ends when the OS says so.
- **Judge on results from before a Pause**: a quick return to the app would skip Checking, but on evidence from another moment.
