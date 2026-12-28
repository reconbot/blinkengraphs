# Services

Which services the Chosen Target runs, and what software is behind them ([`lookups.md`](lookups.md)). The vectors are in [`services.json`](../vectors/lookups/services.json) and [`service-sweep.json`](../vectors/lookups/service-sweep.json).

## The ports

The 40 in [`lookups/ports.json`](../lookups/ports.json) and the one the person typed, `limits.ports_at_once` at a time, one TCP connection each.

- **Only on a button**, or by typing the command ([`cli.md`](cli.md)). The button says to check only a host you may test: connecting to forty ports can look like an attack to whoever runs it.
- **It never signs in with a name or password.** Each opening is the protocol's own first message. A printer and MongoDB are sent nothing: one prints what it gets, and the other says nothing first.
- A port with `tls` is first tried without it, so one that is open and fails at TLS isn't taken for closed. A web port that sends nothing, or wants TLS (`wants_tls`), is asked again over it. Certificates aren't checked here.
- **Closed** is a refused connection, and **no answer** is silence. Local Network access that is off is `denied`, and never silence.
- Listening ends after `port_quiet` without a byte, `port_total` in all, or `service_bytes`.

## Naming what answers

What it says decides, not its port: SSH on 443 is SSH. A port that says nothing known is "Open", with its own words, if they are text, and what the port is usually for.

- **Software goes by [Recog](https://github.com/rapid7/recog)**, Rapid7's patterns under the BSD license in [`lookups/recog/LICENSE`](../lookups/recog/LICENSE), which ships with an app that uses them. [`patterns.json`](../lookups/recog/patterns.json) has them by what is read: a greeting, a `Server` header, a page title, a realm. The first that fits wins, even one that names nothing. They are written for Ruby: `^` and `$` match at every line, and `multiline` lets `.` match line breaks. [`examples.json`](../lookups/recog/examples.json) holds Recog's own examples, which an implementation reads right too.
- A pattern gets 50 ms and a text 1 s where the platform's engine can backtrack, and only the first `recog_text` characters are read.
- **Never from Nmap**, whose list of probes is under a license that would reach the app's own code.
- Databases, directories, MQTT, SMB and Remote Desktop are read from their own specifications.
- **Warned of:** Telnet, since passwords travel unencrypted, and Redis or MQTT that let anyone in.

## Headline

Nothing until every port has been tried. When at least 80% are open and fewer than a third of those say what they are, something on the way, such as a VPN or a firewall, accepts every connection, so the view says that it can't tell. Where Local Network access is off, the note names the platform's own setting; the vector has iOS's.
