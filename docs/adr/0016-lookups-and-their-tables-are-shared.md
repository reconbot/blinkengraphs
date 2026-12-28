# Lookups and their tables are shared

The iPhone app looks up a target's domain, email and services. How it reads them was in the iOS repo's ADRs, and what it knows, some 1,300 names of companies and products beside Recog's patterns, was in Swift source. An Android app would have had to copy both out of Swift, and the two would then drift each time a provider was added.

So the rules are `rules/lookups.md`, `domain.md`, `email.md` and `services.md`; the tables are data in `lookups/`; and the vectors are what the shipping iOS code answers, read through by hand.

- **Tables here, not in an app.** A provider is added once, by a pull request here, and each app takes it with its next spec version. That is slower than an edit in one app, and it is what keeps two apps from naming the same host differently.
- **A table holds what a mark means; the rule says how to match it.** No table holds a regular expression except Recog's, whose cost each app has to bound.
- **Recog is copied here with its license**, made by `lookups/recog/update.py` from commit `f1191e2`, and so is the RFC 7208 test suite, with its own. Both hold email addresses that their authors published, so the check that keeps addresses out of this repo passes over those two directories.
- **Where a table may come from.** Our own rules, written from a product's documentation or from what a site made with it sends. Nothing is copied from Nmap, Wappalyzer, WhatWeb or what is made from them: their licenses would reach every app.
- **Certificates and sockets stay each platform's.** Vectors say whether a chain holds, and don't test the platform's own reading of one.

## Considered options

- **A shared library.** The iOS code is a package without UI, but Android can't use Swift, and Rust would add a second toolchain to both apps for what is mostly tables.
- **Leave the tables in the iOS repo and have Android read them from there.** Rejected: one app would then depend on the other's releases.
