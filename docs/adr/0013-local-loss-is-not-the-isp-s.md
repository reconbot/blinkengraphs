# Local loss is not the ISP's

When Wi-Fi lost 28% of pings to the Gateway, everything past it lost about 28% too. Rule 5 read that as "Gateway OK, icmp://1.1.1.1 losing 28%: ISP problem", Crit, above rule 2's Warn "Local network unstable". The headline blamed the wrong place and called the Gateway OK while the line below said it wasn't.

Rules 3, 5 and 6 now judge Internet members by their loss past the Gateway, and rule 2 is Crit when the local network explains most of a loss that would be Crit at the ISP.

- **Both losses are samples.** Over 30 pings, a shared 28% reads a few points apart on each member. Rule 5 needs every member past 5%, which absorbs most of that: simulated with four members and 28% lost on Wi-Fi alone, it blamed the ISP in 100% of windows before and 8% after, then usually as a second line. With 28% lost at the ISP alone it is unchanged.
- **HTTPS resends what is lost,** so its loss understates the path. With Wi-Fi and the ISP both losing, the ISP can go unnamed until the Wi-Fi is fixed.
- **A Gateway that drops pings to itself but not through itself** can hide loss at the ISP of the same size. The two look the same from this device. One that answers no ping is excluded, and one whose Internet members are fine stays Warn.

## Considered options

- **Only drop "Gateway OK".** Rejected: the headline would still name the ISP.
- **Only raise rule 2 to Crit.** Rejected: the ISP would still be named for a loss it didn't cause.
- **Stop at rule 2, as at rule 1.** Rejected: a Gateway losing 5% would hide an outage past it.
