# blinkengraphs

System monitors for computers, and network check-ups for phones and TVs, that answer at a glance: "why is my computer slow?" and "why isn't my network responding?" This glossary is shared by every platform.

## Language

### The apps

**Monitor App**:
An app that runs all day beside other work, measures the machine and its network, and keeps History: Windows and macOS.
_Avoid_: desktop app

**Check-up App**:
An app opened when something is wrong and closed soon after, that measures the network only, while it is open, and answers about one Chosen Target: phone, tablet and TV.
_Avoid_: mobile app, companion app

### Measuring the machine

**Section**:
One of the five things blinkengraphs watches: CPU, Memory, Network, Disk, Latency. Each Section has one Meter and one area in the Panel.
_Avoid_: category, widget, module

**Metric**:
One named series of numbers a local Probe yields, such as CPU busy, page-ins, or download throughput. A Metric means the same on every platform; each platform maps its own counters to it.
_Avoid_: counter, stat, sensor

**Memory Pressure**:
How close the machine is to running out of memory, as a level the OS judges: normal, warn or critical. It is not "% of RAM used", and not paging, which is its own Metric.
_Avoid_: memory usage, RAM %

**Followed Adapter**:
The network adapter whose Link the Verdict judges: Diagnostics' `via`, either the adapter that currently carries the default route (`auto`) or one the user named.
_Avoid_: interface (overloaded), NIC

### Measuring the network

**Target**:
The host a network Probe measures: an IP address, a name, the Gateway, or, for DNS only, the system resolver. A name is resolved again every 60 seconds and whenever its Link changes, for every kind of Probe alike. A Probe's IP version is its `family`: `auto` takes the first address the resolver returns, and an IP address fixes its own version. A Probe is skipped while its Target doesn't resolve.
_Avoid_: host, endpoint, server

**Chosen Target**:
The one Target a Check-up App, or a command line's Mode, is asked about: what the person typed, pasted or picked. The app's own words call it the target.
_Avoid_: destination, site, ping target

**Mode**:
The kind of question a computer's command line asks about the Chosen Target, named by its first word: check, ping, trace, domain, email, services or speed. It is the command line's counterpart of a view on the phone. Its other commands, such as probe, are not Modes.
_Avoid_: subcommand, tool, view

**Target Check**:
One way of reaching the Chosen Target: Ping, Web, DNS or Port. Each is one Probe, or one per IP version. It counts for nothing until it has answered once.
_Avoid_: service, test

**Reference Host**:
A host known to answer that shows whether the internet works. Two stand for each Internet member of Diagnostics, and one answering is enough. A Chosen Target is never one: its own silence can't say whose fault it is.
_Avoid_: canary, control, fallback

**Lookup**:
One question about the Chosen Target's name or address, asked when its view is opened and not measured over time: a DNS record, a registration, a certificate, a mail server or a port. Laid out by `rules/lookups.md`. It takes no part in the Verdict. The Public Address is a Probe, though the ways it asks are called lookups too.
_Avoid_: check (a Target Check is a Probe), scan, test

**Unanswered**:
A Lookup that got no reply, as opposed to **none**, a reply that says there is nothing. Silence is never shown as absence.
_Avoid_: missing, failed, empty

**Gateway**:
The first-hop router on a Link's default route. Behind a VPN tunnel, which has none, the Gateway is that of the Link carrying the tunnel. A cellular Link has none: its first hop is the carrier's router, not part of the user's network.
_Avoid_: router, default gateway IP

**Link**:
One adapter's current attachment to a network: its interface, its Gateway, and its Access Point when known. Several Links can be active at once, such as Ethernet, Wi-Fi and a VPN; each is measured on its own, and its Probe results and Hop statistics belong to it. The Followed Adapter's Link is the one the Network Section shows.
_Avoid_: connection (overloaded), network

**Public Address**:
The address the internet sees this machine as, one per IP version. Behind NAT it belongs to the router or the carrier, not the Followed Adapter.
_Avoid_: external IP, WAN IP, my IP

**Wi-Fi Network**:
Every Access Point that shares one network name and its credentials. A station's Wi-Fi is one Wi-Fi Network of many Access Points.
_Avoid_: SSID (that is its name), hotspot

**Access Point**:
One radio of a Wi-Fi Network, identified by its BSSID. The Followed Adapter is joined to one Access Point at a time; several can sit behind one Gateway.
_Avoid_: AP, BSSID (that is its identifier), router, base station

**Avoided Access Point**:
An Access Point the user chose to skip. Where the OS allows choosing, blinkengraphs joins another Access Point of the same Wi-Fi Network instead. It stays avoided until the user undoes it.
_Avoid_: blocklist, banned AP

**Probe**:
One thing blinkengraphs measures every Round, written as a URL that is also its identity. A network Probe measures a Target: `icmp://1.1.1.1`, `tcp://1.1.1.1:443`, `dns://system`, `https://1.1.1.1/`, `http://…` for the captive-portal check, `trace://1.1.1.1` for a Hop Trace, `public://ip4` for the Public Address. A local Probe measures the machine: `cpu://`, `memory://`, `disk://…`, `net://…` for one interface's traffic. Each Probe runs on one Link at a time, the one carrying the default route unless set to an adapter. Each result is a success or a failure, with details of its own kind. A Probe the OS refuses to send (iOS and macOS Local Network Privacy) records nothing: that is not a failure.
_Avoid_: ping (only ICMP is a ping), check, test, sensor

**Probe Group**:
A named list of Probes that the user can switch on and off as one, with a default interval each Probe can override. Every config has Diagnostics. A Monitor App's starts with one more, "Default"; a Check-up App's has the Chosen Target's checks.
_Avoid_: schedule, batch

**Diagnostics**:
The built-in Probe Group the Verdict reads. Each member has a role, such as Gateway, Internet ICMP over IPv4, System DNS or Captive Portal. Members can't be added or removed, but their Targets and options can be changed, and the group's Probes all run on one Link. With Diagnostics off, there is no Verdict.
_Avoid_: core probes, system group

**Round**:
One firing of a Probe, stamped with the whole second it started. A Round cut short by a Pause records nothing: only a Round that ran its full timeout while measuring can record a loss.
_Avoid_: tick, cycle, poll

**Hop Trace**:
A continuous traceroute towards a Target that keeps latency and loss for every Hop, in the style of mtr.
_Avoid_: traceroute (implies one-shot), mtr (name of a tool)

**Hop**:
One router on the path to a Target, identified by its TTL distance and the address that answered.
_Avoid_: node, router

**Path**:
One line from this device through the Gateway and the ISP to an Internet Target, each stop in the color of its loss, so where loss starts shows where the fault is. Laid out by `rules/path.md`.
_Avoid_: route (the OS's default route), trace graph

### Explaining

**Finding**:
One rule-based conclusion: a Fault Domain, a severity, and a one-line headline.
_Avoid_: alert, issue, problem

**Verdict**:
The current Findings after Settling, most severe first, drawn from the Diagnostics Probes by their roles; the top one is the headline, such as "Your provider is losing 12% of packets".
_Avoid_: diagnosis, alert, insight

**Answer**:
The Verdict and the Chosen Target's own fault in words for someone who isn't technical: what is at fault, how the app can tell, and what to try. It leads with the nearest fault that explains the trouble, where the Verdict leads with the most severe.
_Avoid_: diagnosis, summary

**Verdict State**:
The one state the Verdict is in: Off, Paused, Offline, Checking (the path is up and nothing can be judged yet) or Judged. Only Judged can say "All clear".
_Avoid_: status, mode, phase

**Settling**:
How a Finding waits a few seconds of firing before the Verdict shows it, and stays a while after it stops, so a blip doesn't change the Verdict.
_Avoid_: debounce, hysteresis, smoothing, Settle Time (that is the network becoming usable)

**Episode**:
One rule's stretch in the Verdict, from the first time it showed to the last, with its worst severity and that moment's headline; what "recent events" lists.
_Avoid_: event, incident, outage, alert

**Fault Domain**:
Where the trouble is: Local Load, LAN, Captive Portal (a sign-in page holding back the internet), ISP, Internet (somewhere on the way there, when the Gateway answers no ping and so the LAN and the ISP can't be told apart), DNS, Remote, ICMP Filtering, Self-Saturation (your own traffic filling the link), VPN (the tunnel or its exit), Offline (no network path at all), Paused (measurements resuming after a Pause, never a fault), or Checking (nothing to judge yet, never a fault).
_Avoid_: root cause, failure type

**Process Snapshot**:
A list of the top processes per Section, taken only while the Panel is open.
_Avoid_: blame log, process history

### Showing

**Meter**:
The always-visible small graph of the series one Section's Probes put on a Meter (their `meter` option).
_Avoid_: icon, sparkline, gauge

**Surface**:
Where a platform keeps Meters in view all the time, such as the Windows taskbar or notification area, or the macOS menu bar. Each platform names its own Surfaces in its own glossary; a platform may have none.
_Avoid_: view

**Panel**:
The detail view that opens from a Meter, a hotkey or the app itself. It shows the Verdict, history graphs, Hop Traces and, where the platform has them, the processes behind the load.
_Avoid_: popup, dashboard, flyout

**Network View**:
A Check-up App's main screen, laid out by `rules/network-view.md`: what is at fault, the Path, and the measurements of the Chosen Target and its network. A Monitor App has the Panel's Network tab instead.
_Avoid_: dashboard, network tab

**Device Tests**:
A mode the user starts from Settings that logs what the app meets in real use (lifecycle, network changes, the Verdict, the first results after each resume) into one plain-text report to copy and paste back to the developer. Laid out by `rules/device-tests.md`.
_Avoid_: debug mode, telemetry, diagnostics (Diagnostics is the Probe Group)

**Record**:
A line a platform writes for scripts and other tools: a result, the Verdict or an exported Row, in one shape on every platform.
_Avoid_: event, entry, log line

**Appearance**:
Light or dark: which Theme, the Light Theme or the Dark Theme, and which of its color sets every Surface and the Panel draw with. The user picks System (the default: follow the OS), Light or Dark in Settings. Labeled "Appearance" in Settings.
_Avoid_: theme, mode

**Theme**:
A named set of colors for Sections, severity, loss and the Panel's surfaces, in a dark Appearance, a light one, or both, and a Style for how graphs and cards are drawn. The user picks a Light Theme, from those with a light Appearance, and a Dark Theme, from those with a dark one; both default to blinkengraphs. The rest ship in `tokens/themes/`, and a user may add one from a file. Labeled "Light Theme" and "Dark Theme" in Settings.
_Avoid_: palette, skin, color scheme

**Pause**:
A stretch of time when blinkengraphs was not measuring: the app suspended or choosing to rest while the machine is idle, the machine asleep, the process killed or not yet started. It lasts until a Settle Time after measuring resumes, so Probes sent before the network is usable again are not counted. On a desktop that wakes from sleep or starts blinkengraphs at sign-in, it lasts until the Wake Delay ends instead. A Pause is not loss and not Offline (Offline is measured: no network path); History shows it as its own state.
_Avoid_: gap, sleep, downtime, outage

**Settle Time**:
How long a network takes to become usable again: after measuring resumes, a Pause lasts this much longer, and a new or changed Link waits this long before it is measured. Each platform sets its own. Not Settling, which is about the Verdict.
_Avoid_: grace period, warm-up

**Wake Delay**:
The seconds after a desktop wakes from sleep, or starts blinkengraphs at sign-in, when nothing is measured, so the machine starts up without blinkengraphs adding to its load. Part of the Pause; it replaces the Settle Time there.
_Avoid_: startup delay, grace, cooldown

**History**:
Every Probe result and Hop statistic a Monitor App keeps for later viewing: Raw for the recent past, Archives beyond it.
_Avoid_: log, timeline

**Raw**:
The results exactly as measured, kept for the last two hours. Short graph ranges draw from Raw.
_Avoid_: RAM, recent buffer, live data

**Archive**:
History at one fixed step: one Row per step for each series of each Probe, and how much of each step was Paused, for a fixed span. Each long graph range draws from exactly one Archive.
_Avoid_: rollup, RRA, tier

**Row**:
The summary of one step of one series in an Archive: its count, losses, sum, min, max and a histogram for percentiles. Written once, when its step ends, and never changed.
_Avoid_: rollup, bucket, minute, consolidated data point
