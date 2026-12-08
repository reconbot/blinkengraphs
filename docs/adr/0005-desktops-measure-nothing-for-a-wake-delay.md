# Desktops measure nothing for a Wake Delay after waking or starting at sign-in

Waking from sleep and signing in set off a burst of work on a desktop: Wi-Fi rejoins, VPNs reconnect, sync clients and updaters start. Measuring through it adds load when the machine has least to spare, and its results mostly describe the startup rather than the network. So on Windows and macOS, after a wake or a launch at sign-in, nothing is measured for `history.wake_delay_s`, 10 s: no Probe, no Hop Trace, no Local Metric sample. The Pause runs until the delay ends, with no settle time after it, since 10 s already covers the network becoming usable (the Windows settle, from device tests, is 2 s).

- **Everything waits, Local Metrics too.** The point is to add no load, and the Meters reading the startup's CPU and disk spike for 10 s says nothing new.
- **Fixed, not jittered.** A random 5–10 s would spread load across many machines waking at once, which a desktop app doesn't face, and would make the vectors nondeterministic.
- **Launch at sign-in, not every launch.** A user who starts the app by hand wants readings now; a launch at sign-in meets the same startup burst as a wake.
- **Desktops only.** iOS has no sleep or sign-in event of its own; a return to the app keeps its settle time.
