# Headlines name URLs, and CPU reports busy only

Headlines carry no URL since [ADR 0015](0015-one-plain-verdict-everywhere.md).

**Headlines name the member's URL.** Headlines named a member by its host alone. With ICMP and HTTPS on the same host, "2606:4700:4700::1111 losing 100%" read as ping loss while ping to that host was fine: the failing member was HTTPS. The URL names the kind of Probe as well as the host, and it is what the user typed in settings. `vectors/verdict/remote-https-ip6.json` is that case. Rule 6 still compares hosts.

**`cpu://` yields `busy` only.** `kernel` is already part of `busy`. `run_queue` is a count with no threshold, and no rule reads either one. A Meter draws one series, so they only cluttered the choice. A config that still names them drops them.
