# Device Tests

A mode on every Monitor App that records what the app meets in real use, so a developer can find bugs and check assumptions no simulator or CI shows: settle times, lifecycle order, what the OS allows. The person running it does as little as possible: one tap to start, one to copy the report.

## Start and stop

- **Start:** one control in Settings, labeled "Device tests". It shows the platform's instructions, then starts recording with one more tap. The instructions are numbered steps in plain words, each something the person does in ordinary use ("Lock the phone once"), ending with how to copy the report.
- **While recording:** the Panel shows that Device Tests are on, with Copy report and Stop beside it. Recording survives a relaunch until stopped.
- **Stop:** one tap. The log stays until the next start, so a report can still be copied.
- A platform may change behavior while recording to measure it, such as a Settle Time of 0 to see the network wake. The instructions say so, and the report header names each change.

## Report

Copied as plain text with one tap. A Check-up App has no Device Tests: its one report ([`network-view.md`](network-view.md), "Report") carries what a developer needs, because people couldn't tell which of several to send.

```
blinkengraphs device test report
app <version> (<build>), spec <version>
<OS> <version>, <device model>
settings: <each setting that changes what is measured or shown>
changed while recording: <each behavior changed, or none>
generated <ISO 8601 time>, recording <on|off>

<time> <kind>: <text>
```

- Each line after the blank one is an event: a local time to the millisecond with its UTC offset, a kind, and plain text.
- Every platform logs these kinds where they apply: `start` and `stop` (the recording), `phase` (the app's lifecycle as the OS reports it), `measure` (measuring starting, with its Settle Time, or stopping), `path` (the default route's Link, up or down, IPv4, IPv6, VPN), `verdict` (each change of the settled Findings: severity and headline), `settle` (each Diagnostics result in the first 15 s after measuring starts, as seconds since the start, the Probe and its RTT or `lost`) and `system` (memory warnings, thermal changes, data protection). A platform adds its own kinds for what only it has.
- No public address and no hop name. Link kinds, Probe names from the Probe Group and names the user gave stay.
- The log stays on the device, capped to about a week of use. Nothing is sent anywhere; the person pastes the report where they choose.

Each platform lists its tests, what each confirms and the ADR it sets, in a device tests page in its own repo.
