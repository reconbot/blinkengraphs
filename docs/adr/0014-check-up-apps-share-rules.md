# Phones and TVs are check-ups of one target, with rules of their own here

The iPhone and Apple TV apps grew into something the desktops aren't: opened for a minute when something is wrong, about one target the person names. Each step was a departure recorded in the iOS repo ([ADR 0002](0002-platforms-may-depart-for-their-normal-use.md)). An Android app is next, with the same normal use, and nothing here would tell it how to behave.

So the spec now names two kinds of app. A **Monitor App** (Windows, macOS) runs all day and keeps History. A **Check-up App** (phone, tablet, TV) measures while it is open and answers about one Chosen Target. What the Check-up Apps share is written here once, with vectors; it was taken from the shipping iOS code, whose results the vectors record.

- **The Verdict stays one thing.** Its rules, input and stats are the same in both kinds. A Check-up App adds a judge of the Chosen Target beside it (`rules/target.md`) and, on a TV, the Answer (`rules/plain-words.md`). Its plain headlines and two Reference Hosts have since become every platform's ([ADR 0015](0015-one-plain-verdict-everywhere.md)).
- **The Chosen Target never judges the internet.** Its silence can't say whose fault it is, so Reference Hosts do. They are two companies' because with one, its outage or a network that blocks it reads as no internet.
- **Rules by kind of app, not by platform.** ADR 0002 rejected platform variants in the rules because every other platform would read branches it never uses. These rules are files a Monitor App can skip whole.
- **`check-up.json`, not `defaults.json`,** holds their settings, for the same reason.
- **iOS keeps as departures only what its OS or its owner's eye decided,** such as two SIMs, the black Theme on Apple TV and how a graph's last point is drawn.

## Considered options

- **Leave the rules in the iOS repo and have Android follow it.** Rejected: Swift would be the specification, and its vectors none.
- **Move the desktops to this model too.** Rejected: they have the baseline and the History that a minute's check never gets.
