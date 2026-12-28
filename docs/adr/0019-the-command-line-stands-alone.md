# The command line stands alone

On Windows and macOS the command line was also the app's remote control. `status` and `watch` asked the running app what it measured, `start`, `restart`, `quit` and `update` managed it, `get` and `set` changed its settings, and `export` and `series` read its History. So the two had to be the same version, a script failed when the app wasn't running, and the same word did different things on Linux, which has no app.

The owner dropped all of it. The command line is a utility, installed with a desktop app or by itself.

| Gone | In its place |
|---|---|
| `status`, `watch` | `check`, and `check --every S`: the network, measured then and there |
| `start`, `restart`, `quit`, `update`, `get`, `set` | The app's own window and menus |
| `export`, `series` | The app's own export |
| `linkcheck` (Windows) | Nothing: no command took it over |
| `[cli.probe]` in the app's settings | Options on the command |

- **CPU, memory and disk leave the terminal.** Only the app's rules read them, and it has the History to judge them by.
- **No settings file.** A command then does the same on every computer, and a script has no state to set up.
- **The app loses a door too:** its pipe or socket for the command line, and the same-version check, can go.
- **One Rust program for Windows, macOS and Linux**, in blinkengraphs-linux on blinkengraphs-rs. The Mac's Swift command line goes once it can take over.

## Considered options

- **Keep the commands and measure when no app runs.** Rejected by the owner: two sources for one answer, and all the version rules stay.
- **A second program for managing the app.** Nobody asked for one, and the app's window does it.
- **A Swift command line on macOS and a Rust one elsewhere.** The Mac could take the phone's lookups as they are, but every command would be written and fixed twice, and drift.
