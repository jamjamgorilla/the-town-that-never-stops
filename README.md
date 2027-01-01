# The Town That Never Stops

A little town that runs by itself, even when nobody's looking. **Every single thing that happens in it is a real commit.**

**[Watch the town](https://jamjamgorilla.github.io/the-town-that-never-stops/)**, or just scroll through the [commits](https://github.com/jamjamgorilla/the-town-that-never-stops/commits/main). They read like a diary.

<!-- now -->
**14,028** things have happened so far. **42** people, **28** places. Mayor: **James**.

### Latest big news

- **Jan 1, 06:00 AM** Harold was found at Spruce House. Harold won't talk about it. Dizzy took first place.
- **Jan 1, 06:00 AM** The statue is gone. There's a note. It says "brb."
- **Jan 1, 11:58 AM** Coach Reggie confessed. Then Claude confessed. Then the goose looked guilty.
- **Jan 1, 12:00 PM** Oscar gave up on the running at noon. It was a good year for it.
- **Jan 1, 12:49 PM** Gary is suing Brenda. Both of them hired Priya.
- **Jan 1, 02:03 PM** The shoes were in the lost and found. Nobody had checked.
<!-- now -->

## How it works

- A GitHub Action wakes up, plays out what happened in town since last time, and makes one commit for each moment. The town makes those itself, under its own name, **The Town**.
- **It updates in huge batches.** It's set to wake up every 10 minutes, but GitHub often waits hours, so hundreds of commits can land at once. The town makes 4 commits for every minute, and the ones it slept through still get made, each with the time it happened. If it looks frozen, it's just waiting for the next batch.
- There's no AI in it while it runs. It's plain Python and dice. People have friends, enemies, money and junk they carry around, and stories that go on for days.
- The website reads the log and plays it back, about an hour behind.

## Just for fun

This is a silly little art project, not spam, and it's not trying to break any records or slow anything down.

- The commits are made by **The Town**, not a person, so they don't fill up anybody's activity graph.
- It only runs for a few seconds at a time, stays in its own repo, and never touches anyone else's.
- Every commit is a real moment in the story. There are no empty ones.

If it's ever a problem for GitHub, open an issue and we'll slow it down or pause it.

## Change the town

- [`town/people.txt`](town/people.txt): add a line and somebody moves in. Delete a line and they leave.
- [`town/places.txt`](town/places.txt): add a line and a new place shows up.
- [`town/settings.json`](town/settings.json): how often things happen (0.25 minutes, so every 15 seconds, is the fastest), and a pause switch.
- [`engine/words.py`](engine/words.py): every joke, dream and disaster the town knows, and a calendar of what happens on special days.
- [`history`](history): just the big news.

Made by Jamjam and Claude.
