# Latency is p95 everywhere

`rtt_ms`, the latency the Verdict judges and the Path shows, was the median of the last 30 s, while a Probe's card and the graphs start at p95. One screen then gave two numbers for one Probe: 87 ms on the Path beside 110 ms on the tile. `rtt_ms` is now p95 of the last 10 s, the ISP stop shows its hop's p95 over its last 10 results rather than its mean over 60, and a user who leaves Settings alone sees one number.

- **The Verdict warns sooner.** "Upload saturated" and "Your DNS server is slow" now need 2 slow replies in 10, close enough together to last `sustain_s`, where they needed 16 in 30. They also clear sooner, once the slow replies are 10 s old. Both keep their thresholds.
- **DNS is the one to watch.** `system-dns` asks for uncached names ([ADR 0004](0004-system-dns-asks-a-random-name-under-microsoft-com.md)), whose slow tail includes the upstream lookup. If healthy networks cross 250 ms, raise that threshold rather than go back to the median. A resolver that is slow on 2% of names, at random, would warn several times an hour.
- **Loss keeps its 30 s.** One lost Round in 10 is 10%, past the 5% line, and stays in the window longer than `sustain_s`, so a single lost ping would raise "Local network unstable". Loss is a share, not a p95, and its rules are unchanged.
- **The baseline stays p10.** It is what the path does with nothing queued, not a reading.
- **The hop table keeps Last, Avg, Best and Worst,** the columns mtr readers know.

## Considered options

- **The median everywhere.** Rejected: it hides the slow tail a person feels.
- **p95 shown, the median judged.** Rejected: a headline would warn, or not, on a number the screen doesn't show.
