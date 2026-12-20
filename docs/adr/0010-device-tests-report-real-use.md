# Device Tests report real use in one shape on every platform

Many decisions wait on a device: each platform's Settle Time, lifecycle order, whether an OS allows a background check. Asking the owner to run each test by hand and describe the result loses detail and costs their time. So each platform records real use in a log the owner copies with one tap and pastes back (`rules/device-tests.md`).

- **In the spec.** The start, the copy and the report's shape are the same everywhere, so one reader understands every platform's report. The tests are each platform's own: iOS has CarPlay and Siri, desktops have sleep and the Wake Delay.
- **Plain text, not Records.** Records are for scripts and keep a fixed schema; this log is read by a person or a developer and changes as questions do.
- **Local only.** blinkengraphs sends nothing anywhere; the owner pastes the report where they choose. No public address or hop name, as in the redacted report.
- **Not crash reports.** MetricKit and Windows Error Reporting stay platform features; a Device Tests report may say where to find them.
