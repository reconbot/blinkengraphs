# A Gateway may ignore ping

A Mac showed "Local network unstable: gateway losing 100%" and a red Gateway while everything past it answered with no loss. Nothing was wrong with that network: what reaches the internet has passed the Gateway.

So rule 2 stays silent when pings through the Gateway arrive, and the Path draws such a Gateway as `ok`. The Apple TV's Answer already judged it so; the comparison moves from there into the Verdict, and every platform has it.

- **The cause isn't told apart.** A router can drop pings to itself or limit how many it answers. On a Mac, Local Network access that is off may look the same: there are reports of `ping` failing with "No route to host" for hosts on the LAN, the error an unreachable host gives too, and Apple's [TN3179](https://developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy) doesn't mention ICMP. The comparison is right for all of them.
- **Bad Wi-Fi still shows.** Every ping to the internet crosses the same Wi-Fi, so its loss reaches them too, and rule 2 fires.

## Considered options

- **An Ok line, "Your router ignores ping".** Rejected for the headline: it asks nothing of the person. The list of steps says it.
- **Only at 100%.** Rejected: a router that limits its replies loses 30% of them with the same healthy path behind it.
- **Probe the Gateway another way when ping fails,** such as TCP to its web page. Rejected: few answer, and on Apple's platforms it brings up the Local Network prompt.
