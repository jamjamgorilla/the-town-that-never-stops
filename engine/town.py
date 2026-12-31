"""The Town That Never Stops: works out what happened in town, one moment at a time.

Everything is plain code and dice. No AI runs here, and the town makes its own commits: one per moment, under its own name.
    python engine/town.py            play up to now and commit (GitHub runs this every 10 minutes)
    python engine/town.py --print 40 print the next 40 moments, change nothing
"""
import json
import random
import re
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import words as W

ROOT = Path(__file__).resolve().parent.parent
ZONE = ZoneInfo("America/New_York")
WHO = "The Town <the-town@example.invalid>"      # the town's own name, so its commits never count as a person's
KINDS = ("home", "shop", "food", "fun", "work", "park", "water")
MAX_CATCH_UP = 24 * 60                           # if GitHub sleeps longer than this, the town skips ahead
MAX_PEOPLE, MAX_PLACES = 70, 64
SMALL = [(i, *r.split("|", 2)) for i, r in enumerate(W.SMALL.strip().splitlines())]
NIGHT = list(enumerate(W.NIGHT.strip().splitlines()))
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "x"
the = lambda s: re.sub(r"^(a|an) ", "the ", s)
def job_text(j):
    """Makes "beekeeper" read like "is a beekeeper"."""
    w = (j or "does a bit of everything").split()
    if w[0].endswith("s") and not w[0].endswith("ss") and "'" not in w[0]:
        return " ".join(w)
    return "is " + ("" if w[0].endswith("ed") else "an " if w[0][0].lower() in "aeiou" else "a ") + " ".join(w)


clean = lambda s, n: re.sub(r"[^\w .,'&!?()-]", "", s).strip()[:n]


def lines(name):
    out = []
    for row in (ROOT / "town" / name).read_text(encoding="utf-8-sig").splitlines():
        if row.strip() and not row.lstrip().startswith("#"):
            p = [clean(x, 60) for x in row.split("|")] + ["", ""]
            if p[0] and slug(p[0]) != "x":
                out.append(p[:3])
    return out


def new_state(t):
    return {"clock": t, "count": 0, "people": {}, "places": {}, "friends": {}, "stories": [], "last": {}, "past": [], "used": {}, "mayor": None, "bands": 0, "weather": "clear"}


class Town:
    def __init__(self, state):
        self.s = state
        self.r = random.Random(f"{state['clock']}-{state['count']}")
        self.move = {}

        self.leaving = None

    # --- Looking things up ---
    def name(self, i):
        return self.s["people"][i]["n"]

    def here(self, i):
        return i in self.s["people"]

    def open_places(self, kinds=None):
        return [k for k, p in self.s["places"].items() if p["st"] == "open" and (not kinds or p["k"] in kinds)]

    def place(self, kinds=None):
        o = self.open_places(kinds) or self.open_places() or list(self.s["places"])
        return self.r.choice(o)

    def busy(self):
        return {v for st in self.s["stories"] for k, v in st["v"].items() if k in "abc"}

    def pair_key(self, a, b):
        return "|".join(sorted((a, b)))

    def like(self, a, b, n=0):
        k = self.pair_key(a, b)
        v = max(-100, min(100, self.s["friends"].get(k, 0) + n))
        if n:
            self.s["friends"][k] = v
        return v

    def go(self, who, where):
        if self.here(who) and where in self.s["places"] and self.s["people"][who]["at"] != where:
            self.s["people"][who]["at"] = where
            self.move[who] = where

    # --- People and places coming and going ---
    def add_person(self, name, job, trait, src):
        i = slug(name)
        if i in self.s["people"]:
            return i
        homes = [k for k, p in self.s["places"].items() if p["k"] == "home" and p["st"] == "open"] or list(self.s["places"])
        full = {h: sum(q["home"] == h for q in self.s["people"].values()) for h in homes}
        home = min(homes, key=lambda h: (full[h], h))
        self.s["people"][i] = {"n": name, "job": job_text(job), "trait": trait or "hard to describe", "home": home, "at": home, "money": 50, "has": [], "look": self.r.randrange(10 ** 6), "src": src, "with": None, "since": self.s["clock"]}
        return i

    def add_place(self, name, kind, src, st="open"):
        i = slug(name)
        if i in self.s["places"]:
            return i
        taken = {p["lot"] for p in self.s["places"].values()}
        self.s["places"][i] = {"n": name, "k": kind if kind in KINDS else "shop", "lot": next(n for n in range(10 ** 4) if n not in taken), "st": st, "look": self.r.randrange(10 ** 6), "src": src}
        return i

    def drop_person(self, i):
        for q in self.s["people"].values():
            if q["with"] == i:
                q["with"] = None
        del self.s["people"][i]
        self.s["friends"] = {k: v for k, v in self.s["friends"].items() if i not in k.split("|")}
        self.s["stories"] = [t for t in self.s["stories"] if i not in t["v"].values()]
        if self.s["mayor"] == i:
            self.s["mayor"] = None

    def drop_place(self, i):
        del self.s["places"][i]
        self.s["stories"] = [t for t in self.s["stories"] if i not in t["v"].values()]
        for q in self.s["people"].values():
            if q["home"] == i:
                q["home"] = self.place(("home",))
            if q["at"] == i:
                q["at"] = q["home"]

    def read_files(self):
        """Follows town/people.txt and town/places.txt. Returns news for lines somebody added or took out."""
        news, places, people = self.s.setdefault("news", []), lines("places.txt")[:MAX_PLACES], lines("people.txt")[:MAX_PEOPLE + 40]
        first = not self.s["people"]
        want = {slug(p[0]) for p in places}
        for n, k, _ in places:
            if slug(n) not in self.s["places"]:
                i = self.add_place(n, k, "file")
                news += [] if first else [[f"{n} is brand new in town, and people are already lined up outside.", i]]
        for i in [k for k, p in self.s["places"].items() if p["src"] == "file" and k not in want]:
            if len(self.s["places"]) > 3:
                n = self.s["places"][i]["n"]
                self.drop_place(i)
                news.append((f"{n} got knocked down. People stood around and said \"huh\".", self.place()))
        want = {slug(p[0]) for p in people}
        for n, j, tr in people:
            if slug(n) not in self.s["people"]:
                i = self.add_person(n, j, tr, "file")
                news += [] if first else [[f"{n} moved into town. {n} {self.s['people'][i]['job']}. So far: {self.s['people'][i]['trait']}.", self.s["people"][i]["home"]]]
        boss = next((slug(n) for n, j, _ in people if re.search(r"\bmayor\b", j.lower())), None)
        self.s["boss"] = boss                      # a mayor written in people.txt can't be voted out
        self.s["mayor"] = boss or self.s["mayor"]
        for i in [k for k, p in self.s["people"].items() if p["src"] == "file" and k not in want]:
            if len(self.s["people"]) > 4:
                n = self.name(i)
                self.drop_person(i)
                news.append((f"{n} packed up and left town, waving the whole way.", self.place()))
        return news

    # --- Filling in the words ---
    def fresh(self, key, options):
        """Picks one, but not one of the ones it picked lately."""
        old = self.s["used"].setdefault(key, [])
        n = len(options)
        i = self.r.choice([k for k in range(n) if k not in old] or range(n))
        old.append(i)
        del old[: max(0, len(old) - n * 2 // 3)]
        return options[i]

    def fill(self, text, v):
        lists = {"food": W.FOODS, "animal": W.ANIMALS, "excuse": W.EXCUSES, "saying": W.SAYINGS, "rumor": W.RUMORS, "hobby": W.HOBBIES, "feeling": W.FEELINGS, "dwho": W.DREAM_WHO, "dwhat": W.DREAM_WHAT, "sound": W.SOUNDS, "name2": W.PETNAMES}

        def one(m):
            k = m.group(1)
            if k in ("a", "b", "c", "w"):
                return self.name(v[k])
            if k in ("p", "q", "q2"):
                return self.s["places"][v[k]]["n"]
            if k == "thex":
                return the(v["x"])
            if k == "animals":
                n = self.fresh("animal", W.ANIMALS)
                return {"goose": "geese"}.get(n, n + "s")
            if k in ("feeling2", "hobby2"):
                return self.fresh(k[:-1], lists[k[:-1]])
            if k == "sound2":
                k = "sound"
                s = self.fresh(k, W.SOUNDS)
                return s[0].upper() + s[1:]
            if k in lists and k not in v:
                v[k] = self.fresh(k, lists[k])
            return str(v[k])
        out = re.sub(r"\{(\w+)\}", one, text)
        out = re.sub(r"\b([Aa]) (?=(?:owl|onion)\b)", r"\1n ", out)
        return out.replace('".', '."').replace('?."', '?"').strip()

    # --- What a moment changes ---
    def effects(self, fx, v):
        got = {}
        a, b = v.get("a"), v.get("b")
        for e in fx.split():
            if re.fullmatch(r"[+-]\d+", e):
                if a and b:
                    self.like(a, b, int(e))
            elif e[0] == "$":
                who = v.get(e[1])
                if who and self.here(who):
                    self.s["people"][who]["money"] = max(0, self.s["people"][who]["money"] + int(e[2:]))
                    if e == "$a10" and b:
                        self.s["people"][b]["money"] = max(0, self.s["people"][b]["money"] - 10)
            elif e.startswith("fx="):
                got["fx"] = e[3:]
            elif e == "big":
                got["big"] = 1
            elif e.startswith("st="):
                self.s["places"][v["p"]]["st"] = e[3:]
            elif e == "marry":
                self.s["people"][a]["with"], self.s["people"][b]["with"] = b, a
            elif e == "mayor":
                self.s["mayor"] = self.s.get("boss") or v["w"]
            elif e == "new":
                v["a"] = self.add_person(v["n"], v["job"], v["trait"], "town")
            elif e == "build":
                v["q"] = self.add_place(v["newname"], v["newkind"], "town", "building")
            elif e == "leave":
                self.leaving = a
            elif e == "gone":
                self.leaving = v["p"]
            elif e == "finish":
                self.s["places"][v["q"]]["st"] = "open"
            elif e in ("@get", "getx"):
                if v["x"] not in self.s["people"][a]["has"]:
                    self.s["people"][a]["has"] = (self.s["people"][a]["has"] + [v["x"]])[-5:]
            elif e in ("@lose", "@give"):
                self.s["people"][a]["has"].remove(v["x"])
                if e == "@give":
                    self.s["people"][b]["has"] = (self.s["people"][b]["has"] + [v["x"]])[-5:]
        return got

    # --- Stories ---
    def start_story(self, night, only=None):
        s, r = self.s, self.r
        going = {t["k"] for t in s["stories"]}
        free = [i for i in s["people"] if i not in self.busy()]
        r.shuffle(free)
        pairs = [(a, b) for a in free[:14] for b in free[:14] if a != b]
        options = [k for k in W.STORIES if k not in going and s["clock"] - s["last"].get(k, -10 ** 9) > W.REST.get(k, 4) * 1440 and (W.STORIES[k][0] == "night") == night]
        r.shuffle(options)
        for k in [only] if only else options:
            need, *rest = W.STORIES[k]
            v = {}
            if need in ("leaver", "closer") and len(free) < 5 or k == "election" and s.get("boss"):
                continue
            if need in ("Walt", "Dizzy"):
                if slug(need) not in free or len(free) < 2:
                    continue
                v = {"a": slug(need), "b": next(i for i in free if i != slug(need))}
            elif need == "married":
                m = [(a, b) for a, b in pairs if s["people"][a]["with"] == b]
                if not m:
                    continue
                v = dict(zip("ab", r.choice(m)))
            elif need == "pair:friends":
                m = [(a, b) for a, b in pairs if self.like(a, b) >= 22 and not s["people"][a]["with"] and not s["people"][b]["with"]]
                if not m or len(free) < 3:
                    continue
                v = dict(zip("ab", max(m, key=lambda q: self.like(*q) + r.random() * 9)))
                v["c"] = next(i for i in free if i not in v.values())
            elif need == "mayor":
                m = s["mayor"]
                if m not in free or len(free) < 3:
                    continue
                v = dict(zip("abc", [m] + [i for i in free if i != m]))
            elif need == "leaver":
                m = [i for i in free if s["people"][i]["src"] == "town" and not s["people"][i]["with"] and i != s["mayor"]]
                if not m or sum(q["src"] == "town" for q in s["people"].values()) < 10:
                    continue
                v = {"a": m[0], "b": next(i for i in free if i != m[0]), "n": self.name(m[0])}
            elif need == "closer":
                m = [q for q in self.open_places() if s["places"][q]["src"] == "town" and s["places"][q]["k"] != "home" and not any(q in t["v"].values() for t in s["stories"])]
                if not m or len(s["places"]) < 38:
                    continue
                v = {"a": free[0], "b": free[1], "p": r.choice(m)}
                v["n"] = s["places"][v["p"]]["n"]
            elif need == "new":
                left = [n.split("|") for n in W.NEWCOMERS if slug(n.split("|")[0]) not in s["people"]]
                if len(s["people"]) >= MAX_PEOPLE or not left:
                    continue
                v = dict(zip(("n", "job", "trait"), r.choice(left)))
            elif need == "newplace":
                count = len(s["places"])
                homes = sum(p["k"] == "home" for p in s["places"].values())
                if len(free) < 2 or count >= MAX_PLACES or count >= len(s["people"]) + 6:
                    continue
                have = {p["n"] for p in s["places"].values()}
                left = [h + "|home" for h in W.HOUSES if h not in have] if homes * 5 < len(s["people"]) + 3 else []
                kinds = {re.sub(r"^.*'s ", "", n) for n in have}
                left = left or [x for x in W.SHOPS if "The " + x.split("|")[0] not in have and x.split("|")[0] not in have and x.split("|")[0].replace("{n}'s ", "") not in kinds]
                if not left:
                    continue
                v = {"a": free[0], "b": free[1]}
                n, kind = r.choice(left).split("|")
                v["newname"], v["newkind"] = n.replace("{n}", self.name(v["a"])), kind
            else:
                if len(free) < 4:
                    continue
                v = dict(zip("abc", free))
            kinds = next((x[2:].split(",") for x in rest if x.startswith("p:")), None)
            taken = {t["v"].get("p") for t in s["stories"]}
            spots = [p for p in self.open_places(kinds) if p not in taken] or self.open_places(kinds)
            if not spots:
                continue
            v["p"] = v.get("p") or r.choice(spots)
            v["q2"] = r.choice([p for p in self.open_places() if p != v["p"]] or spots)
            has = s["people"][v["a"]]["has"] if "a" in v else []
            v["x"] = r.choice(has) if has else self.fresh("things", W.THINGS)
            v["fest"], v["w"] = self.fresh("fests", W.FESTS), r.choice([v[z] for z in "abc" if z in v] or [None])
            if k == "band":
                v["band"] = self.fresh("bands", W.BANDS)
            s["stories"].append({"k": k, "i": 0, "next": s["clock"], "v": v})
            s["last"][k] = s["clock"]
            return True
        return False

    def story_step(self, t):
        steps = [x for x in W.STORIES[t["k"]][1:] if x[0].isdigit()]
        _, _, text, fx = steps[t["i"]].split("|", 3)
        v = t["v"]
        for once in ("food", "excuse", "sound"):       # a new one each step; names and animals stay the same
            v.pop(once, None)
        if t["k"] == "build" and t["i"] == 0:
            got = self.effects(fx, v)
            said = self.fill(text, v)
        else:
            said = self.fill(text, v)
            got = self.effects(fx, v)
        at = next((slug(m) for m in re.findall(r"at=([^=]+?)(?: big| fx=\w+|$)", fx)), None)
        at = at if at in self.s["places"] else v.get("q") if "{q}" in text else v["p"]
        t["i"] += 1
        if t["i"] >= len(steps):
            self.s["stories"].remove(t)
            if t["k"] in W.PAST:
                self.s["past"] = (self.s["past"] + [self.fill(W.PAST[t["k"]], v)])[-30:]
        else:
            lo, hi = map(int, steps[t["i"]].split("|")[:2])
            t["next"] = self.s["clock"] + self.r.randint(lo, max(lo, hi))
        who = [v[z] for z in "abc" if z in v and self.here(v[z]) and "{" + z + "}" in text]
        return said, who, at, got, t["k"]

    # --- Small moments ---
    def small(self, hour):
        s, r = self.s, self.r
        for _ in range(60):
            i, tag, where, text = r.choice(SMALL)
            if i in s["used"].get("small", []):
                continue
            a, b = r.sample(sorted(s["people"]), 2)
            pa = s["people"][a]
            v = {"a": a, "b": b, "job": pa["job"], "trait": pa["trait"]}
            if tag == "R" and s["weather"] != "rain" or tag == "S" and s["weather"] != "snow":
                continue
            if tag == "F" and self.like(a, b) < 15 or tag == "E" and self.like(a, b) > -10:
                continue
            if tag in "ol":
                if not pa["has"]:
                    continue
                v["x"] = r.choice(pa["has"])
            elif tag == "g":
                v["x"] = self.fresh("things", W.THINGS)
            if tag == "h":
                if not s["past"]:
                    continue
                v["past"] = r.choice(s["past"])
                if self.name(a) in v["past"]:
                    continue
            at = pa["at"] if where == "any" and s["places"][pa["at"]]["st"] == "open" and s["places"][pa["at"]]["k"] != "home" and r.random() < .6 else self.place(None if where == "any" else where.split(","))
            if s["places"][at]["k"] == "home" and where == "any":
                at = self.place(("food", "shop", "fun", "work", "park", "water"))
            v["p"] = at
            fx = " ".join(re.findall(r"(?<= )(?:[+-]\d+|\$\w-?\d+|@\w+)(?= |$)", text))
            said = self.fill(re.sub(r" (?:[+-]\d+|\$\w-?\d+|@\w+)(?= |$)", "", text), v)
            if len(said) > 170:
                continue
            old = s["used"].setdefault("small", [])
            old.append(i)
            del old[: max(0, len(old) - 100)]
            got = self.effects(fx, v)
            if fx and re.fullmatch(r"\+[45]", fx.split()[0]):
                got["fx"] = "heart"
            return said, [a, b] if "{b}" in text else [a], at, got, "small"
        a = r.choice(sorted(s["people"]))
        return f"{self.name(a)} did nothing for a whole minute, on purpose.", [a], s["people"][a]["at"], {}, "small"

    def night(self):
        s, r = self.s, self.r
        text = self.fresh("night", W.NIGHT.strip().splitlines())
        a, b = r.sample(sorted(s["people"]), 2)
        out = "Earl " in text or "sleepwalking" in text
        if "Earl" in text:
            if not self.here("earl"):
                return self.night()
            a = "earl"
        at = self.place(("food", "shop", "fun", "work", "park", "water")) if "{p}" in text else s["people"][a]["home"]
        v = {"a": a, "b": b, "p": at}
        said = self.fill(text, v)
        who = [a] if "{a}" in text or "Earl" in text else []
        return said, who, at if out or not who else None, {}, "night"

    # --- One moment ---
    def schedule(self, hour, story_people):
        """A few people walk somewhere that makes sense for the time of day."""
        folks = [i for i in self.s["people"] if i not in story_people]
        for i in self.r.sample(folks, min(len(folks), 4 if hour in (7, 8, 12, 17, 22, 23) else 2)):
            p = self.s["people"][i]
            if i == "earl":
                self.go(i, self.place() if hour >= 21 or hour < 6 else p["home"])
            elif hour >= 22 or hour < 7:
                self.go(i, p["home"])
            elif hour in (8, 12, 13, 18):
                self.go(i, self.place(("food",)))
            elif hour < 17:
                self.go(i, self.place(("work", "shop", "food", "park", "water")))
            else:
                self.go(i, self.place(("fun", "park", "food", "home")))

    def tick(self, t, step, news):
        s, r = self.s, self.r
        s["clock"] = t
        s["count"] += 1
        self.r = r = random.Random(f"{t}-{s['count']}")
        self.move = {}
        now = datetime.fromtimestamp(t * 60, ZONE)
        h = now.hour
        night = h >= 23 or h < 6
        if r.random() < step / 200:
            cold = now.month in (12, 1, 2)
            s["weather"] = r.choice(["clear", "clear", "clear", "clouds", "clouds", "snow" if cold else "rain", "rain", "fog"])
        self.schedule(h, self.busy())
        due = [x for x in s["stories"] if x["next"] <= t and (not night or W.STORIES[x["k"]][0] == "night" or 0 < x["i"] and x["k"] in ("outage", "soup", "fire", "light", "raccoon"))]
        # stories keep to a pace, so a busy hour still has small moments in it
        chance = (.0012 if night else .0045) * step
        room = sum((W.STORIES[x["k"]][0] == "night") == night for x in s["stories"]) < (1 if night else 7)
        today = W.CALENDAR.get(f"{now:%m-%d %H:%M}") if now.second == 0 else None
        if today:
            a, b = r.sample(sorted(s["people"]), 2)
            at = "town-hall" if "Town Hall" in today and "town-hall" in s["places"] else self.place(("food", "shop", "fun", "work", "park", "water"))
            out = (self.fill(today, {"a": a, "b": b, "p": at}), [i for i, k in ((a, "{a}"), (b, "{b}")) if k in today], at, {"big": 1, "fx": "party"}, "news")
        elif news:
            text, at = news.pop(0)                 # waits in state.json, so nobody's welcome gets lost
            at = at if at in s["places"] else self.place()
            out = (text, [], at, {"big": 1, "fx": "party"}, "news")
        elif due:
            out = self.story_step(min(due, key=lambda x: x["next"]))
        elif room and r.random() < chance * (3 if len(s["stories"]) < 3 else 1) and self.start_story(night):
            out = self.story_step(s["stories"][-1])
        elif night and r.random() < .93:
            out = self.night()
        else:
            out = self.small(h)
        text, who, at, got, kind = out
        if self.leaving:                           # somebody left or something closed, now that it's been said
            gone, self.leaving = self.leaving, None
            (self.drop_person if gone in s["people"] else self.drop_place)(gone)
            who, at = [i for i in who if self.here(i)], at if at in s["places"] else self.place()
            got["gone"] = gone
        for i in who:
            if at:
                self.go(i, at)
        e = {"at": at, "who": who, "k": kind, **got}
        if self.move:
            e["mv"] = dict(self.move)
        places = {k: p["st"] for k, p in s["places"].items() if k == at and p["st"] != "open"}
        if places or "st" in e or got.get("big"):
            e["st"] = {k: p["st"] for k, p in s["places"].items()}
        e["w"] = s["weather"]
        return now, text, {k: v for k, v in e.items() if v not in (None, [])}

    def view(self):
        """What the website needs to draw the town at the start of an hour."""
        s = self.s
        return {"people": {i: [p["n"], p["at"], p["look"]] for i, p in s["people"].items()}, "places": {i: [p["n"], p["k"], p["lot"], p["st"], p["look"]] for i, p in s["places"].items()}, "w": s["weather"], "n": s["count"], "mayor": s["mayor"]}


# --- Files and commits ---
def play(state, until, step, limit=None):
    """Plays the town and hands back (time, text, {file: new text}) for every moment."""
    town, files, out = Town(state), {}, []
    news = town.read_files()

    def get(path):
        if path not in files:
            f = ROOT / path
            files[path] = f.read_text(encoding="utf-8") if f.exists() else ""
        return files[path]
    t = state["clock"] - state["clock"] % step + step
    while t <= until and (limit is None or len(out) < limit):
        when = datetime.fromtimestamp(t * 60, ZONE)
        utc = datetime.fromtimestamp(t * 60, UTC)
        path = f"log/{utc:%Y-%m-%d}/{utc:%H}.txt"
        old = get(path)
        if not old:
            old = "start | " + json.dumps(town.view(), separators=(",", ":"), ensure_ascii=False) + "\n"
        now, text, extra = town.tick(t, step, news)
        ch = {path: old + f"{now:%H:%M} | {text} | " + json.dumps({"t": t, **extra}, separators=(",", ":"), ensure_ascii=False) + "\n"}
        if extra.get("big"):
            h = f"history/{now:%Y-%m}.md"
            page = get(h) or f"# {now:%B %Y}\n\nThe big things that happened in town.\n"
            day = f"\n## {now:%A}, {now:%B} {now.day}\n\n"
            ch[h] = page + ("" if day in page else day) + f"- **{now:%I:%M %p}** {text}\n"
        files.update(ch)
        out.append((when, text, ch, bool(extra.get("big"))))
        t += step
    return out, get


def readme(state, moments, get):
    old = get("README.md")
    if "<!-- now -->" not in old:
        return None
    big = [(w, x) for w, x, _, b in moments if b][-4:]
    keep = re.findall(r"^- \*\*(.*?)\*\* (.*)$", old.split("<!-- now -->")[1], re.MULTILINE)
    rows = ([f"- **{a}** {b}" for a, b in keep] + [f"- **{w:%b} {w.day}, {w:%I:%M %p}** {x}" for w, x in big])[-6:]
    mayor = state["people"][state["mayor"]]["n"] if state["mayor"] else "nobody, and it shows"
    now = f"\n**{state['count']:,}** things have happened so far. **{len(state['people'])}** people, **{len(state['places'])}** places. Mayor: **{mayor}**.\n\n### Latest big news\n\n" + "\n".join(rows) + "\n"
    a, _, c = old.split("<!-- now -->")
    return a + "<!-- now -->" + now + "<!-- now -->" + c


def git(*a, data=None):
    return subprocess.run(["git", *a], cwd=ROOT, input=data, capture_output=True, check=True).stdout


def commit(moments, state, get):
    """Writes all the commits in one go (git fast-import), each with its own minute on it."""
    head = git("rev-parse", "HEAD").decode().strip()
    out = []
    for n, (when, text, ch, _) in enumerate(moments):
        if n == len(moments) - 1:
            ch = {**ch, "state.json": json.dumps(state, indent=0, ensure_ascii=False) + "\n"}
            page = readme(state, moments, get)
            if page:
                ch["README.md"] = page
        msg, stamp = text.encode(), f"{int(when.timestamp())} {when:%z}"
        out.append(f"commit refs/heads/town-new\nmark :{n + 1}\nauthor {WHO} {stamp}\ncommitter {WHO} {stamp}\ndata {len(msg)}\n".encode() + msg + b"\n" + (f"from {head}\n".encode() if n == 0 else b""))
        for path, body in ch.items():
            b = body.encode()
            out.append(f"M 100644 inline {path}\ndata {len(b)}\n".encode() + b + b"\n")
    git("fast-import", "--quiet", "--force", "--depth=50", data=b"".join(out))
    git("reset", "--hard", "-q", "town-new")
    git("branch", "-D", "town-new")


def main():
    settings = json.loads((ROOT / "town/settings.json").read_text(encoding="utf-8-sig"))
    gap = float(settings.get("minutes_between_commits", 5))
    step = .25 if gap < .5 else .5 if gap < 1 else min(60, int(gap))       # 15 seconds is the fastest it goes
    now = int(time.time() // 60)
    f = ROOT / "state.json"
    state = json.loads(f.read_text(encoding="utf-8")) if f.exists() else new_state(now - 60)
    sys.stdout.reconfigure(encoding="utf-8")
    if "--print" in sys.argv:
        for w, text, _, big in play(state, 10 ** 12, step, int(sys.argv[sys.argv.index("--print") + 1]))[0]:
            print(f"{w:%a %H:%M} {'**' if big else '  '} {text}")
        return
    if settings.get("paused"):
        state["clock"] = now
        print("The town is paused (town/settings.json).")
        return
    state["clock"] = max(state["clock"], now - MAX_CATCH_UP)
    moments, get = play(state, now, step)
    if moments:
        commit(moments, state, get)
    print(f"{len(moments)} new moments, {state['count']} in all")


if __name__ == "__main__":
    main()
