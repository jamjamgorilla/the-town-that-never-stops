# The Town That Never Stops

A little town that runs by itself, even when nobody's looking. **Every single thing that happens in it is a real commit.**

**[Watch the town](https://jamjamgorilla.github.io/the-town-that-never-stops/)**, or just scroll through the [commits](https://github.com/jamjamgorilla/the-town-that-never-stops/commits/main). They read like a diary.

<!-- now -->
**75** things have happened so far. **41** people, **27** places. Mayor: **James**.

### Latest big news

- **Dec 29, 12:52 AM** Brenda moved into town. Brenda runs the soup club. So far: nobody has seen the soup.
- **Dec 29, 12:53 AM** Chuck moved into town. Chuck sells ladders door to door. So far: is afraid of heights.
- **Dec 29, 01:00 AM** Moira moved into town. Moira writes mystery novels. So far: gives away the ending.
- **Dec 29, 01:01 AM** Bucky moved into town. Bucky digs holes. So far: fills most of them.
- **Dec 29, 01:02 AM** Lorraine moved into town. Lorraine drives the ice cream truck. So far: only at dawn.
- **Dec 29, 01:03 AM** Ferris moved into town. Ferris builds very small bridges. So far: nobody has crossed one.
<!-- now -->

## How it works

- Every 10 minutes or so, a GitHub Action wakes up, plays out what happened in town since last time, and makes one commit for each moment. The town makes those itself, under its own name, **The Town**.
- There's no AI in it while it runs. It's plain Python and dice. People have friends, enemies, money and junk they carry around, and stories that go on for days.
- The website reads the log and plays it back, about an hour behind.

## Change the town

- [`town/people.txt`](town/people.txt): add a line and somebody moves in. Delete a line and they leave.
- [`town/places.txt`](town/places.txt): add a line and a new place shows up.
- [`town/settings.json`](town/settings.json): how often things happen, and a pause switch.
- [`engine/words.py`](engine/words.py): every joke, dream and disaster the town knows.
- [`history`](history): just the big news.

Made by Jamjam and Claude.
