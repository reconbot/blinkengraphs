# One Verdict, in plain words, everywhere

The phone and TV apps reworded the Verdict: "Your provider is losing 23% of packets" where the desktops said "Gateway OK, icmp://1.1.1.1 losing 23%: ISP problem". They also judged the internet by two hosts, so that Cloudflare being down or blocked didn't read as no internet. Both were kept to them ([ADR 0014](0014-check-up-apps-share-rules.md)). The owner wants the new Verdict on every platform.

- **The plain headlines are the rules' own.** No platform rewords them, so a person reads the same sentence on each of their devices, and command lines and Episodes match the screen.
- **No URL in a headline.** This replaces the headline half of [ADR 0006](0006-headlines-name-urls-and-cpu-reports-busy.md). It named URLs because a host alone read as failed ping when HTTPS had failed. The evidence under the headline says which Probe it was. Only rule 6 names hosts, because there the host is the news.
- **Three wordings of rule 3 are one.** Whether the Gateway answered is in the evidence too.
- **Two Reference Hosts judge the internet,** Cloudflare and Google as on the phone, in `defaults.json` so that a platform can override them. A desktop then sends Google up to four Probes a second all day, where a phone does only while its app is open. A member that is switched off sends to neither.
- **The Chosen Target's judge and the TV's Answer stay the Check-up Apps'.** A Monitor App has no target to judge.
- **Local rules keep their words:** "CPU pinned at 96%" is plain already.

## Considered options

- **Words only, with one host on the desktops.** The same outage at Cloudflare would then be "No internet from your provider" on the computer and nothing on the phone beside it.
- **Ask the second host only while the first loses.** Less traffic, but its stats need a window of results before they mean anything, so the false alarm would come first.
