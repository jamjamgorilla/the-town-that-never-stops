# The Town That Never Stops

A little town that runs by itself, even when nobody's looking. **Every single thing that happens in it is a real commit.**

**[Watch the town](https://jamjamgorilla.github.io/the-town-that-never-stops/)**, or just scroll through the [commits](https://github.com/jamjamgorilla/the-town-that-never-stops/commits/main). They read like a diary.

<!-- now -->
**58** things have happened so far. **25** people, **22** places. Mayor: **James**.

### Latest big news

- **Dec 29, 12:45 AM** James moved into town. James is the mayor. So far: funny, and knows it.
<!-- now -->

## How it works

- Once an hour, a GitHub Action wakes up, plays out the last hour in town, and makes one commit for each moment. The town makes those itself, under its own name, **The Town**.
- There's no AI in it while it runs. It's plain Python and dice. People have friends, enemies, money and junk they carry around, and stories that go on for days.
- The website reads the log and plays it back, about an hour behind.

## Change the town

- [`town/people.txt`](town/people.txt): add a line and somebody moves in. Delete a line and they leave.
- [`town/places.txt`](town/places.txt): add a line and a new place shows up.
- [`town/settings.json`](town/settings.json): how often things happen, and a pause switch.
- [`engine/words.py`](engine/words.py): every joke, dream and disaster the town knows.
- [`history`](history): just the big news.

Made by Jamjam and Claude.
