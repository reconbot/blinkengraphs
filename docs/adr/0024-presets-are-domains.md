# Presets are domains

The Cloudflare and Google presets were 1.1.1.1 and 8.8.8.8. An address has no registration, name servers, records or certificate names, so the Domain view had almost nothing to show for a target the app offers itself.

- **The presets are `one.one.one.one` and `dns.google`,** the names those addresses have in reverse DNS. They lead to the same servers, so what is measured stays the same, the DNS check still answers, and each is still the Reference Host it was. My router stays `gateway`.
- **They keep the names Cloudflare and Google,** and so do their addresses when typed.
- **1.1.1.1 typed is an address like any other,** with its own IP version alone. The preset has both, as every name does.
- **A preset offers no domain above it.** The first one is on screen when the app first opens, where "Check one.one.one" would help nobody.
- **The first preset now needs DNS.** Diagnostics measures by address, so a broken DNS server is named as the fault and not taken for no internet.

## Considered options

- **`cloudflare.com` and `google.com`.** They also have mail for the Email view, which the resolvers' names don't. The owner chose the names of the servers already measured.
