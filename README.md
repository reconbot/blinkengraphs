<p align="center"><img src="https://raw.githubusercontent.com/reconbot/blinkengraphs/main/brand/icon.svg" width="96" height="96" alt="blinkengraphs icon: three bars in blue, green and light blue"></p>

<h1 align="center">blinkengraphs</h1>

<p align="center"><strong>Is it my computer, my Wi-Fi, or my internet provider?</strong></p>

<p align="center"><a href="#download">Windows</a> · <a href="#download">Mac</a> · <a href="#download">iPhone, iPad and Apple TV</a> · <a href="#download">Android</a> · <a href="#how-it-works">How it works</a></p>

When a page won't load or a call breaks up, blinkengraphs tells you where the trouble is in one plain sentence, and shows the graphs behind it. On a computer it sits in the taskbar or menu bar and watches CPU, memory, disk, network and latency. On a phone or TV it checks the network that device is on.

<p align="center">
  <img align="top" src="https://raw.githubusercontent.com/reconbot/blinkengraphs-win/main/docs/screenshots/panel-isp-loss-overview.png" height="420" alt="Windows: the verdict reads Gateway OK, 1.1.1.1 losing 23%: ISP problem, above latency graphs">
  &nbsp;
  <img align="top" src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/main/docs/screenshots/isp-loss-dark-top.png" height="420" alt="iPhone: the same internet provider fault, with the path from phone to internet colored by loss">
</p>

<p align="center"><sub>The same fault on Windows and iPhone: the router is fine, the internet provider is dropping packets.</sub></p>

## Download

| Platform | Get it | Before you install |
|---|---|---|
| **Windows 11** (Intel, AMD, Arm) | [Download the installer](https://github.com/reconbot/blinkengraphs-win/releases/latest) · [how to install](https://github.com/reconbot/blinkengraphs-win#install) | Signed. No administrator rights needed for a per-user install |
| **macOS 26** or later (Apple silicon, Intel) | [Download the app](https://github.com/reconbot/blinkengraphs-mac/releases/latest) · [how to install](https://github.com/reconbot/blinkengraphs-mac#install) | Not notarized by Apple: you allow it once in System Settings |
| **iPhone and iPad**, iOS 18 or later | [Download the IPA](https://github.com/reconbot/blinkengraphs-ios/releases/latest/download/blinkengraphs-unsigned.ipa) · [how to install](https://github.com/reconbot/blinkengraphs-ios#install) | Not on the App Store: you sideload it with your Apple ID |
| **Android** phones and tablets, Android 12 or later | [Build it from source](https://github.com/reconbot/blinkengraphs-android#building) | New: no download yet |
| **Apple TV**, tvOS 18 or later | [Build it with Xcode](https://github.com/reconbot/blinkengraphs-ios#building) | No download yet |
| **Linux** command line (Intel, AMD, Arm) | [Download the program](https://github.com/reconbot/blinkengraphs-linux/releases/latest) · [how to install](https://github.com/reconbot/blinkengraphs-linux#install) | One file for any distribution. No root needed to run it |

Free, with no account and no telemetry.

## What it tells you

The sentence at the top is the **Verdict**. Some of what it can say:

| Verdict | What it means |
|---|---|
| Your router isn't answering | The trouble is in your home or office: the router, or the Wi-Fi or cable to it. |
| Your provider is losing 23% of packets | Your router is fine. The trouble is past it, at your internet provider. |
| Upload saturated (10.7 MB/s): 87 ms vs 12 ms normal | Something on your side, such as a backup, is filling the connection. |
| Your DNS server is slow (412 ms) | Sites are slow to start loading because looking up their names is slow. |
| This network wants you to sign in | Hotel or café Wi-Fi is waiting for you to sign in. |
| CPU pinned at 96% | It's the computer, not the network. Windows and Mac only. |
| All clear | Nothing it checks is wrong. |

It also recognizes broken IPv4 or IPv6, blocked ping, a VPN fault, a fault at one remote site, and low memory or a busy disk.

## The apps

| Windows | Mac |
|---|---|
| Live graphs in the taskbar or tray. Click one for the Verdict, history and the busiest processes. | The same in the menu bar. |
| <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-win/main/docs/screenshots/panel-cpu-pinned-overview.png" width="340" alt="Windows: CPU pinned at 96%, with the busiest processes"> | <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-mac/main/docs/screenshots/panel-cpu-pinned-overview.png" width="340" alt="Mac: CPU pinned at 96%, with the busiest processes"> |

| iPhone and iPad | Apple TV |
|---|---|
| Network checks while the app is open, on Wi-Fi and cellular. iOS doesn't let apps see system CPU or memory. | The same checks for the network the TV is on, readable from the sofa. |
| <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/main/docs/screenshots/cellular-light-top.png" width="220" alt="iPhone on 5G: All clear, with a latency chart"> | <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-ios/main/docs/screenshots/tv-wifi-dark.png" width="520" alt="Apple TV on Wi-Fi: Your internet is working, with a latency chart and the path to Cloudflare"> |

| Android phones and tablets |
|---|
| The iPhone app's checks and lookups: Connection, Domain, Email and Services. |
| <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-android/main/docs/screenshots/phone.png" width="220" alt="Android on Wi-Fi: All clear, with the path from the device to Cloudflare"> &nbsp; <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-android/main/docs/screenshots/domain-top.png" width="220" alt="Android: who runs a domain and what its website was built with"> &nbsp; <img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-android/main/docs/screenshots/services.png" width="220" alt="Android: the services found on a host"> |

The graphs are always in view. This is the Windows taskbar, on a dark and a light theme, while an upload fills the connection:

<p align="center"><img src="https://raw.githubusercontent.com/reconbot/blinkengraphs-win/main/docs/screenshots/strip-upload-saturation.png" width="462" alt="Five taskbar graphs: CPU, memory, network, disk and ping, with ping in red"></p>

Screenshots are rendered from demo data by each app's CI on every change, so they show the current version.

## How it works

Every second, blinkengraphs sends small **Probes** to your router and to two well-known internet hosts, so one of them being down isn't mistaken for no internet, in several ways: ping, HTTPS, DNS, and a **Hop Trace** that times each router along the way. Comparing which ones fail shows where the fault is. You can add your own Probes, written as URLs such as `https://example.com/` or `icmp://192.168.1.10`.

- **History:** scroll back from the last minute to a year.
- **Public Address:** your IPv4 and IPv6 as the internet sees them.
- **Small footprint:** the Windows app takes about 1% of one CPU core and 21 MB of memory, [measured in CI](https://github.com/reconbot/blinkengraphs-win/actions/workflows/ci.yml).
- **Command line:** the same answer in a terminal, on [Windows](https://github.com/reconbot/blinkengraphs-win#command-line), [Mac](https://github.com/reconbot/blinkengraphs-mac#command-line) and [Linux](https://github.com/reconbot/blinkengraphs-linux#commands).

Inspired by [iStat Menus](https://bjango.com/mac/istatmenus/), [MenuMeters](https://github.com/yujitach/MenuMeters), [gping](https://github.com/orf/gping) and [mtr](https://www.bitwizard.nl/mtr/).

## Repositories

| Repo | Contents |
|---|---|
| [blinkengraphs](https://github.com/reconbot/blinkengraphs) | Start here: what it is, downloads, and the shared spec |
| [blinkengraphs-win](https://github.com/reconbot/blinkengraphs-win) | Windows 11 app and command line (Rust) |
| [blinkengraphs-linux](https://github.com/reconbot/blinkengraphs-linux) | Linux command line (Rust) |
| [blinkengraphs-mac](https://github.com/reconbot/blinkengraphs-mac) | macOS menu bar app (Swift) and command line (Rust) |
| [blinkengraphs-ios](https://github.com/reconbot/blinkengraphs-ios) | iPhone, iPad and Apple TV app (Swift) |
| [blinkengraphs-android](https://github.com/reconbot/blinkengraphs-android) | Android app (Kotlin) |
| [blinkengraphs-kit](https://github.com/reconbot/blinkengraphs-kit) | Swift package the Apple apps share |
| [blinkengraphs-rs](https://github.com/reconbot/blinkengraphs-rs) | Rust crates the Windows and Linux programs share |

## For developers: the spec

This repository holds the shared spec that keeps every platform consistent. It contains no app code: each app is native and implements the spec ([why](docs/cross-platform.md)), pins a tagged version of it, and runs its test vectors in CI. A rule change is a PR here plus one PR per platform ([`docs/sync.md`](docs/sync.md)). Versions are cut by release-please from Conventional Commits; a breaking rule change is a major version.

| Path | Contents |
|---|---|
| [`CONTEXT.md`](CONTEXT.md) | Vocabulary: Section, Metric, Probe, Verdict, Finding, Fault Domain… |
| [`rules/verdict.md`](rules/verdict.md) | The Verdict rules |
| [`rules/verdict-state.md`](rules/verdict-state.md) | The Verdict's five states and what moves it between them |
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
| [`rules/target.md`](rules/target.md) | Phone and TV apps: the one target, its checks, the hosts that judge the internet, and who is at fault |
| [`rules/plain-words.md`](rules/plain-words.md) | Phone and TV apps: the public address line, and the TV's Answer |
| [`rules/speed-test.md`](rules/speed-test.md) | Phone and TV apps: the speed test, on a button |
| [`rules/network-view.md`](rules/network-view.md) | Phone and TV apps: what the screen shows, in what order, and the report |
| [`rules/lookups.md`](rules/lookups.md) | Phone and tablet apps: looking up the target's domain, email and services, and reading what strangers send |
| [`rules/domain.md`](rules/domain.md) | Registration, name servers, certificate, who runs a site and what it was built with |
| [`rules/hostnames.md`](rules/hostnames.md) | The hostnames found under a domain, which are live in public DNS, and its service records |
| [`rules/certificate-names.md`](rules/certificate-names.md) | The hostnames under a domain from public certificates, and the index file they are read from |
| [`rules/email.md`](rules/email.md) | Mail servers, SPF, DMARC, DKIM, MTA-STS and BIMI |
| [`rules/services.md`](rules/services.md) | Which ports to try, and naming what answers |
| [`rules/cli.md`](rules/cli.md) | Command lines: asking about one target in a mode, such as `ping`, `domain` or `email` |
| [`rules/records.md`](rules/records.md) | Records: results, the Verdict and exported Rows as JSON Lines and CSV, for command lines and exports |
| [`defaults.json`](defaults.json) | Shared defaults: Diagnostics, Probe Groups, intervals, timeouts and history lengths. Platforms override it per [`rules/defaults.md`](rules/defaults.md) |
| [`check-up.json`](check-up.json) | What the phone and TV apps, and the command lines' modes, share beyond `defaults.json`: presets, options, graph span and speed test |
| [`lookups/`](lookups/) | What the lookups know: companies by their marks, internet providers, ports, web products, [Recog](lookups/recog/LICENSE)'s patterns, and limits |
| [`vectors/verdict/`](vectors/verdict/) | Test vectors: inputs and the Findings each platform must produce |
| [`vectors/verdict-settling/`](vectors/verdict-settling/) | Test vectors: the rules' Findings over time and the Verdict Settling shows |
| [`vectors/verdict-state/`](vectors/verdict-state/) | Test vectors: the Verdict's state and what it shows, over time |
| [`vectors/episodes/`](vectors/episodes/) | Test vectors: the Verdict over time and the Episodes it makes |
| [`vectors/probe-url/`](vectors/probe-url/) | Probe URLs → normalized URLs |
| [`vectors/probe-stats/`](vectors/probe-stats/) | Raw results → Probe stats |
| [`vectors/hop-trace/`](vectors/hop-trace/) | Hop results → hop table |
| [`vectors/hop-display/`](vectors/hop-display/) | Hop table → rows shown, silent runs folded |
| [`vectors/hop-latency/`](vectors/hop-latency/) | Hop Trace sweeps → each Hop's latency graph, lined up by sweep |
| [`vectors/path/`](vectors/path/) | Gateway, target and hop table → the Path's stops |
| [`vectors/path-inputs/`](vectors/path-inputs/) | Probes with their roles and stats, and hop tables → the Path's target and stops |
| [`vectors/target/`](vectors/target/) | Typed text → the Chosen Target |
| [`vectors/target-checks/`](vectors/target-checks/) | Target and options → its Probes and the Reference Hosts |
| [`vectors/target-verdict/`](vectors/target-verdict/) | Checks and network Findings over time → the network, the target's fault, or neither |
| [`vectors/reference-hosts/`](vectors/reference-hosts/) | Diagnostics members → the hosts that stand for each, and which one the Verdict reads |
| [`vectors/answer/`](vectors/answer/) | Diagnostics, checks and speed → the Answer |
| [`vectors/address-line/`](vectors/address-line/) | Public Address readings → the line shown |
| [`vectors/cli/`](vectors/cli/) | Command line words → mode, target and options, and the records modes print |
| [`vectors/speed-test/`](vectors/speed-test/) | Bytes over time → rate, and rate → grade |
| [`vectors/lookups/`](vectors/lookups/) | Records, replies and pages → what the lookups say of them |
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

## License

[MIT](LICENSE)
