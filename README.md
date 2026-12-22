# blinkengraphs

Live CPU, memory, disk, network and latency graphs where you can always see them, and a plain-language answer to two questions: **why is my computer slow?** and **why isn't my network responding?** Inspired by iStat Menus, MenuMeters, gping and mtr.

<p>
  <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-win/ci-screenshots/main/panel-isp-loss-overview.png" height="420" alt="Windows Panel during ISP packet loss">
  <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/ci-screenshots/main/isp-loss-dark-top.png" height="420" alt="iOS during the same ISP packet loss">
</p>

## Download

| Platform | Status | Get it |
|---|---|---|
| **Windows 11** (x64, ARM64) | v1.0 | [Latest release](https://github.com/reconbot/blinkengraphs-win/releases/latest) · [source](https://github.com/reconbot/blinkengraphs-win) |
| **macOS** (menu bar) | planned | [blinkengraphs-mac](https://github.com/reconbot/blinkengraphs-mac) |
| **iOS** (network diagnosis) | v1.0, build from source and sideload | [Latest release](https://github.com/reconbot/blinkengraphs-ios/releases/latest) · [source](https://github.com/reconbot/blinkengraphs-ios) |

## The apps

Each platform is native and implements this spec ([`docs/cross-platform.md`](docs/cross-platform.md)). The iOS and macOS apps share their Swift rules code through [blinkengraphs-kit](https://github.com/reconbot/blinkengraphs-kit).

| Windows 11 | iOS |
|---|---|
| Meters in the taskbar or tray, and a Panel with the Verdict, history graphs, Hop Traces and the processes behind CPU, memory, disk and network load. | Network diagnosis while the app is open: the Verdict, latency and loss over 1m to 7d, Target cards, a Hop Trace and the Public Address. No CPU or memory: iOS doesn't expose them. |
| <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-win/ci-screenshots/main/panel-isp-loss-network.png" width="380" alt="Windows Panel, network view"> | <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/ci-screenshots/main/range-24h-isp-loss-dark.png" width="220" alt="iOS, 24 hours of latency"> <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/ci-screenshots/main/wifi-light-bottom.png" width="220" alt="iOS Hop Trace, light"> |

Screenshots are rendered by each app's CI from demo data.

## What it shows

- **Meters:** small always-visible graphs, as tray icons or a strip in the taskbar.
  ![Taskbar Strip](https://raw.githubusercontent.com/reconbot/blinkengraphs-win/ci-screenshots/main/strip-upload-saturation.png)
- **Verdict:** names the fault: your LAN or Wi-Fi, your ISP, IPv4 or IPv6 broken, DNS, ping filtering, a remote host, a VPN, a captive portal, your own upload filling the link, or local CPU, memory or disk load.
- **Probes:** anything written as a URL: ICMP, TCP, DNS, HTTP(S), an mtr-style hop trace, the Public Address, and the machine's CPU, memory, disk and network. Latency is graphed like gping.
- **Public Address:** your IPv4 and IPv6 as the internet sees them, from two independent lookups.
- **Footprint:** a feature in its own right. The Windows version uses under 1% of one core, about 16 MB of RAM and a 6.5 MB exe.

## This repository

The shared spec that keeps every platform consistent. It contains no app code.

| Path | Contents |
|---|---|
| [`CONTEXT.md`](CONTEXT.md) | Vocabulary: Section, Metric, Probe, Verdict, Finding, Fault Domain… |
| [`rules/verdict.md`](rules/verdict.md) | The Verdict rules |
| [`rules/probe-stats.md`](rules/probe-stats.md) | Loss, RTT, baseline and jitter from raw Probe results |
| [`rules/hop-trace.md`](rules/hop-trace.md) | Hop Trace sweeping and the hop table |
| [`rules/probe.md`](rules/probe.md) | A Probe as a URL: schemes, hosts, parameters, options, results and normalizing |
| [`rules/probe-group.md`](rules/probe-group.md) | Probe Groups, and Diagnostics: the fixed members the Verdict reads |
| [`rules/defaults.md`](rules/defaults.md) | How a platform's overrides merge over `defaults.json` |
| [`rules/history.md`](rules/history.md) | Rounds, Raw, Archives, graph ranges and buckets |
| [`rules/graph-aggregate.md`](rules/graph-aggregate.md) | What a Row holds, and p50/p95/p99/avg/max per graph bucket |
| [`rules/public-address.md`](rules/public-address.md) | The Public Address per IP version, from a DNS and an HTTPS lookup |
| [`rules/episodes.md`](rules/episodes.md) | Episodes: each rule's stretch in the Verdict, kept as recent events |
| [`rules/path.md`](rules/path.md) | The Path: this device, the Gateway, the ISP and the target in one line, colored by loss |
| [`rules/network-view.md`](rules/network-view.md) | The Network View: its sections, their order, and the report it copies |
| [`rules/records.md`](rules/records.md) | Records: results, the Verdict and exported Rows as JSON Lines and CSV, for command lines and exports |
| [`defaults.json`](defaults.json) | Shared defaults: Diagnostics, Probe Groups, intervals, timeouts and history lengths. Platforms override it per [`rules/defaults.md`](rules/defaults.md) |
| [`vectors/verdict/`](vectors/verdict/) | Test vectors: inputs and the Findings each platform must produce |
| [`vectors/verdict-settling/`](vectors/verdict-settling/) | Test vectors: the rules' Findings over time and the Verdict Settling shows |
| [`vectors/episodes/`](vectors/episodes/) | Test vectors: the Verdict over time and the Episodes it makes |
| [`vectors/probe-url/`](vectors/probe-url/) | Probe URLs → normalized URLs |
| [`vectors/probe-stats/`](vectors/probe-stats/) | Raw results → Probe stats |
| [`vectors/hop-trace/`](vectors/hop-trace/) | Hop results → hop table |
| [`vectors/hop-display/`](vectors/hop-display/) | Hop table → rows shown, silent runs folded |
| [`vectors/hop-latency/`](vectors/hop-latency/) | Hop Trace sweeps → each Hop's latency graph, lined up by sweep |
| [`vectors/path/`](vectors/path/) | Gateway, target and hop table → the Path's stops |
| [`vectors/defaults/`](vectors/defaults/) | Defaults and overrides → merged defaults |
| [`vectors/sketch/`](vectors/sketch/) | Histogram index, encoding and merged aggregates |
| [`vectors/records/`](vectors/records/) | Records → JSON and exact CSV lines |
| [`vectors/meters/`](vectors/meters/) | Meter normalization vectors (network cube root, latency scale) |
| [`vectors/public-address/`](vectors/public-address/) | Lookup answers → Public Address reading |
| [`brand/`](brand/) | The app icon (`icon.svg`) every platform renders its formats from |
| [`tokens/`](tokens/) | Colors and thresholds in [W3C design-token](https://www.designtokens.org/) format, with a light palette and the shipped [Themes](tokens/README.md#themes) |
| [`fixtures/scenarios/`](fixtures/scenarios/) | Synthetic histories for screenshots and previews |
| [`docs/sync.md`](docs/sync.md) | How a change flows through every repo |
| [`docs/access-points.md`](docs/access-points.md) | Proposal: diagnosing and avoiding failing Access Points |
| [`docs/cross-platform.md`](docs/cross-platform.md) | Why each platform is native and they share a spec instead of code |

Platform repos pin a tagged version of this spec and run its vectors in CI. Versions are cut by release-please from Conventional Commits: a breaking rule change is a major version. A rule change is a PR here plus one PR per platform.

Everything here, vectors, fixtures and tokens included, is authored in this repo. Platforms implement it; none generates it.

## License

MIT OR Apache-2.0
