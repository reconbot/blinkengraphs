# Loss is counted in pings, and blamed on nobody unseen

A phone on "Moderate" Wi-Fi said "Your provider is losing 32% of packets". Pings to the same hosts lost 6%, and the router had answered no ping at all.

- **The 32% weren't packets.** They were HTTPS checks that didn't finish within their second. Each takes several round trips, and TCP waits about a second before it sends a lost packet again, so one lost packet fails the check. ADR 0013 says that HTTPS understates loss, since it resends; with a short timeout it overstates it instead. Rule 5's number and severity now come from pings wherever pings get through.
- **Nobody could say it was the provider.** Rule 2 rightly keeps quiet about a Gateway that ignores ping (ADR 0017), but that also hides what the Wi-Fi loses. With the Gateway unseen the headline says where the loss was met, on the way to the internet, and the Fault Domain is `Internet`, a new one, so that no app draws or says "ISP" beside it.
- **When rule 5 fires is unchanged:** every Internet member still has to lose 5%.
- **"No internet from your provider" keeps its words.** Rule 3 is an outage, and losing half of everything through Wi-Fi that still holds a connection is rare.

## Considered options

- **Longer HTTPS timeouts.** Rejected here: they would change every graph and every other rule, and the count would still not be of packets.
- **Read the first hop of the Hop Trace in the Gateway's place.** Rejected: the same routers limit those replies too. In the report above that hop read 50%, and the hops past it 6%.
