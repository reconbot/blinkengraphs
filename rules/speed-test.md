# Speed test

Weak Wi-Fi resends what it loses, so it can pass every ping and still be too slow for video. A Check-up App measures that on a button, and a command line when asked for `speed` ([`cli.md`](cli.md)), never on its own: it is no Probe and feeds no Verdict. The addresses and limits are [`check-up.json`](../check-up.json) `speed_test`.

## Measuring

- A download, then an upload of zeros, each ending after `seconds` or its byte limit. Requests run a few at once, one after another.
- **Rate:** from samples `[seconds since the start, bytes so far]`, the bytes between the last sample and the last one at or before the ramp, over the time between them, in Mbps (10⁶ bits). The ramp is `min(ramp_s, last time / 3)`, and an unsent sample `[0, 0]` stands before the first. TCP speeds up during it, and an upload first fills the OS's buffers. Nothing moved gives no rate. `vectors/speed-test/rate.json` is the authority, to within 0.01.
- An upload that fails leaves the download's result standing. A Link change during the test, or a server that refuses, gives no result and says so.
- **The router's ping,** the median before the test beside the median during it, is shown and not judged: routers answer pings after they forward traffic, so a busy one can be slow to answer while the Wi-Fi is fine.

## What it says

`vectors/speed-test/grade.json` is the authority.

| Download | Grade |
|---|---|
| Under `hd_mbps` | Too slow for HD video |
| Under `uhd_mbps` | Enough for HD video, not for 4K |
| Otherwise | Enough for 4K video |

8 Mbps for HD is [Apple's figure](https://support.apple.com/en-us/118405); 15 for 4K is [Netflix's](https://help.netflix.com/en/node/306). A rate has one decimal under 10 Mbps and none above.

The result stays until the app closes, with its age, and the connection it was measured on once that isn't the one in use. Where the app shows the Answer ([`plain-words.md`](plain-words.md)), a result up to `answers_for_s` old, on the Link in use, changes an Ok one:

- **Slow:** Warn "Your internet is slow", "Nothing is lost, but it downloads at {rate}, and HD video needs 8."
- **Otherwise** the reason gains a line: "It downloads at {rate} and uploads at {rate}."

A test fills the line and can lose pings itself, so an Ok Answer from before it is held until `answer_held_s` after it: past the 30 s loss window and the Verdict's hold.

## Whose server

Cloudflare's, the addresses [its own client](https://github.com/cloudflare/speedtest) uses, which Cloudflare doesn't promise to outside apps. Not M-Lab, which [publishes the address](https://www.measurementlab.net/aup/) of everyone who tests. Not a flood of pings to the router: it measures how fast the router's processor answers, and can cause the fault it looks for.
