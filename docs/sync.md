# Keeping the repositories in sync

| Repo | Role |
|---|---|
| reconbot/blinkengraphs | The spec and the landing page. Source of truth for terms, rules, vectors, fixtures, tokens, defaults and brand; all authored here |
| reconbot/blinkengraphs-win, reconbot/blinkengraphs-mac, reconbot/blinkengraphs-ios | Implement the spec natively, pinned to a spec release |
| reconbot/blinkengraphs-android | Implements the spec natively in Kotlin, pinned to a spec release. It shares no code with the others, so a change for the phone apps needs a PR there as well as in the kit and iOS |
| reconbot/blinkengraphs-linux | The command line for Windows, macOS and Linux ([ADR 0019](adr/0019-the-command-line-stands-alone.md)). Pins blinkengraphs-rs, and the spec through it |
| reconbot/blinkengraphs-kit | The Swift package the iOS and macOS apps share, pinned to a spec release. Each Apple app pins a kit tag and the same spec tag |
| reconbot/blinkengraphs-rs | The Rust crates the Windows app and the command line share, pinned to a spec release. Each program pins a blinkengraphs-rs tag; Windows also pins the same spec tag, for the icon |

## When a change touches several repos

| Change | Do, in order |
|---|---|
| Rule, threshold or token | 1. Spec PR with the prose in `rules/` and its vectors, or the token edit.<br>2. Merge it. release-please cuts a spec release; a vector whose `expected` changed is a breaking release (`feat!:`).<br>3. In every platform repo, a PR that implements the change, bumps the pinned spec tag and passes the vectors. For iOS and macOS, the kit PR comes first and releases; for Windows and Linux, the blinkengraphs-rs PR does. The app PRs then bump their pins. |
| Shared default | 1. Spec PR that edits `defaults.json`. A default a vector depends on is a rule change instead.<br>2. Merge it; release-please cuts a spec release.<br>3. In every platform repo, a PR that bumps the pinned spec. |
| A company, product, port or other mark in `lookups/` | Spec PR, with a vector where a rule reads it in a new way; each app that has lookups takes it with its next spec bump. Write it from the product's own documentation or from what it sends, never from another detector's list ([ADR 0016](adr/0016-lookups-and-their-tables-are-shared.md)). |
| Platform default | A PR in that platform repo that edits its `defaults.override.json`, with the reason in its ADRs. |
| Icon or brand (`brand/`) | Spec PR. Each platform's next spec bump re-renders its icon formats from `brand/icon.svg`; none commits its own icon art. |
| Term in `CONTEXT.md` | Spec PR first, using the `domain-modeling` skill. Then rename the term in code, UI and docs in each platform repo. |
| Something one platform needs that the spec lacks | Spec PR first, unless it is a departure for that platform's normal use. |
| A platform departs from a rule for its normal use ([ADR 0002](adr/0002-platforms-may-depart-for-their-normal-use.md)) | An ADR in that platform's repo naming the rule it replaces; its tests skip any vector that no longer applies, by name. A spec PR follows if every platform would benefit. |
| An app's install steps, oldest supported OS or way to download | That repo's README and the Download table in the spec README, which people new to blinkengraphs read first. |
| A repo is added or renamed | Update the Repositories table in every README, the Download table in the spec README, and the roles table above. |
| Shared conventions (`CLAUDE.md` rules, `.claude/settings.json`) | Apply the same edit to all eight repos. The eight `.claude/settings.json` files are identical. |

## Done means

- Every platform repo pins the latest spec release, or has an open PR moving to it.
- That release's vectors pass in every platform's CI, or for Windows and Linux in blinkengraphs-rs'.
- The spec README's Download table shows each platform's status and latest release.
