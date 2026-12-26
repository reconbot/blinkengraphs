# Latency is p95 everywhere

`rtt_ms`, the latency the Verdict judges and the Path shows, was the median of the recent window, while a Probe's card and the graphs start at p95. One screen then gave two numbers for one Probe: 87 ms on the Path beside 110 ms on the tile. `rtt_ms` is now p95, the ISP stop shows its hop's p95 rather than its mean, and a user who leaves Settings alone sees one number.

- **The Verdict warns sooner.** With 30 replies, "Upload saturated" and "Your DNS server is slow" now need 3 slow ones where they needed 16. Both keep their thresholds, and a rule still waits `sustain_s` to show. Rules that judge loss are unchanged.
- **DNS is the one to watch.** `system-dns` asks for uncached names ([ADR 0004](0004-system-dns-asks-a-random-name-under-microsoft-com.md)), whose slow tail includes the upstream lookup. If healthy networks cross 250 ms, raise that threshold rather than go back to the median.
- **The baseline stays p10.** It is what the path does with nothing queued, not a reading.
- **The hop table keeps Last, Avg, Best and Worst,** the columns mtr readers know.

## Considered options

- **The median everywhere.** Rejected: it hides the slow tail a person feels.
- **p95 shown, the median judged.** Rejected: a headline would warn, or not, on a number the screen doesn't show.
