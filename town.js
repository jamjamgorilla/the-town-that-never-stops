/* Draws the town and plays back what happened in it. The page only reads files: log/ has one line per commit. */
"use strict";
const REPO = "jamjamgorilla/the-town-that-never-stops", LOCAL = /^(localhost|127\.)/.test(location.hostname);
const RAW = LOCAL ? "" : `https://raw.githubusercontent.com/${REPO}/main/`, ZONE = "America/New_York";
let late = 70;                       // minutes behind: the town commits an hour at a time
const $ = id => document.getElementById(id), cv = $("c"), g = cv.getContext("2d");
const still = matchMedia("(prefers-reduced-motion:reduce)").matches;
for (const [id, p] of [["commits", "commits/main"], ["history", "tree/main/history"], ["people", "blob/main/town/people.txt"]]) $(id).href = `https://github.com/${REPO}/${p}`;

// --- The town as it is right now on screen ---
let state = null, people = {}, places = {}, weather = "clear", count = 0, clock = 0, moments = [], at = 0, mode = "live", nextAt = 0, bubble = null, follow = true, fx = [], dark = 0, darkUntil = 0;
const cam = { x: 0, y: 0, z: 1, tx: 0, ty: 0 };
const hash = (n, k) => { let v = Math.imul(n ^ (k * 0x9e3779b1), 0x85ebca6b); v ^= v >>> 13; v = Math.imul(v, 0xc2b2ae35); return ((v ^ v >>> 16) >>> 0) / 2 ** 32; };
const pick = (a, n, k) => a[Math.floor(hash(n, k) * a.length)];
const LOTS = []; for (let x = -7; x <= 7; x++) for (let y = -7; y <= 7; y++) LOTS.push([x, y]);
LOTS.sort((a, b) => Math.max(Math.abs(a[0]), Math.abs(a[1])) - Math.max(Math.abs(b[0]), Math.abs(b[1])) || Math.atan2(a[1], a[0]) - Math.atan2(b[1], b[0]));
const lot = p => LOTS[p.lot % LOTS.length];
const TW = 172, TH = 90, iso = (x, y) => [(x - y) * TW / 2, (x + y) * TH / 2];

// --- Loading ---
const files = new Map();
const hourPath = m => { const d = new Date(m * 6e4).toISOString(); return `log/${d.slice(0, 10)}/${d.slice(11, 13)}.txt`; };
async function hour(m, again) {
  const p = hourPath(m);
  if (again || !files.has(p)) {
    const r = await fetch(RAW + p, { cache: "no-cache" }).catch(() => null);
    if (!r || !r.ok) return files.get(p) || null;
    const [first, ...rest] = (await r.text()).trim().split("\n");
    files.set(p, { start: JSON.parse(first.slice(first.indexOf("{"))), list: rest.map(row => { const a = row.indexOf(" | "), b = row.lastIndexOf(" | {"); return { ...JSON.parse(row.slice(b + 3)), text: row.slice(a + 3, b) }; }) });
  }
  return files.get(p);
}
async function loadState() { const r = await fetch(RAW + "state.json", { cache: "no-cache" }); if (!r.ok) throw Error("no town yet"); state = await r.json(); }
async function loadHours(from, to, again) {
  const hs = []; for (let m = Math.floor(from / 60) * 60; m <= to; m += 60) hs.push(m);
  return (await Promise.all(hs.map(m => hour(m, again && m + 60 >= to)))).filter(Boolean);
}
function begin(h) {                    // set the stage from the first line of an hour
  const s = h.start; people = {}; places = {}; weather = s.w; count = s.n;
  for (const [i, [n, k, l, st, look]] of Object.entries(s.places)) places[i] = { n, k, lot: l, st, look };
  for (const [i, [n, a, look]] of Object.entries(s.people)) addPerson(i, n, a, look);
}
function spot(i, a) {                  // where somebody stands at a place
  const p = places[a] || Object.values(places)[0], [x, y] = lot(p), h = people[i].look;
  return [x - .36 + hash(h, p.lot + 1) * .72, y + .34 + hash(h, p.lot + 9) * .07];
}
function addPerson(i, n, a, look) { people[i] = { n, at: a, look, path: [], x: 0, y: 0, step: 0 }; [people[i].x, people[i].y] = spot(i, a); }
function walk(i, a) {
  const p = people[i]; if (!p || !places[a]) return;
  const [ax, ay] = lot(places[p.at] || places[a]), [bx, by] = lot(places[a]), end = spot(i, a); p.at = a;
  const side = bx >= p.x ? bx - .5 : bx + .5;
  p.path = Math.abs(ax - bx) + Math.abs(ay - by) < .1 ? [end] : [[p.x, ay + .5], [side, ay + .5], [side, by + .5], [end[0], by + .5], end];
  if (still) { [p.x, p.y] = end; p.path = []; }
}

// --- One moment happens ---
function happen(e, quiet) {
  clock = e.t; count++; weather = e.w || weather;
  if (e.st) for (const [i, st] of Object.entries(e.st)) {
    if (places[i]) places[i].st = st;
    else if (state.places[i]) { const p = state.places[i]; places[i] = { n: p.n, k: p.k, lot: p.lot, st, look: p.look }; }
  }
  if (e.gone) { delete people[e.gone]; delete places[e.gone]; }
  if (e.k === "move_in" || e.k === "news") for (const [i, p] of Object.entries(state.people)) if (!people[i] && e.text.startsWith(p.n)) addPerson(i, p.n, places[p.home] ? p.home : Object.keys(places)[0], p.look);
  for (const [i, a] of Object.entries(e.mv || {})) { if (quiet && people[i] && places[a]) { people[i].at = a; [people[i].x, people[i].y] = spot(i, a); people[i].path = []; } else walk(i, a); }
  addRow(e);
  if (quiet) return;
  $("num").textContent = count.toLocaleString("en-US");
  if (places[e.at]) {
    const [x, y] = lot(places[e.at]), who = (e.who || []).find(i => people[i] && people[i].at === e.at);
    bubble = { text: e.text, x, y, who: null, t: performance.now(), big: e.big, place: e.at, first: who };
    if (e.fx === "dark") darkUntil = performance.now() + 25e3; else if (e.fx) fx.push({ k: e.fx, x, y, t: performance.now(), seed: e.t });
    if (follow) [cam.tx, cam.ty] = iso(x, y);
  }
}
const timeOf = (m, o) => new Date(m * 6e4).toLocaleString("en-US", { timeZone: ZONE, ...o });
let lastDay = "";
function addRow(e) {
  const day = timeOf(e.t, { weekday: "long", month: "long", day: "numeric" }), log = $("log");
  if (day !== lastDay) { const d = document.createElement("li"); d.className = "day"; d.textContent = day; log.prepend(d); lastDay = day; }
  const li = document.createElement("li"), t = document.createElement("time"), s = document.createElement("span");
  t.textContent = timeOf(e.t, { hour: "2-digit", minute: "2-digit", hourCycle: "h23" }); s.textContent = e.text; if (e.big) s.className = "big";
  li.append(t, s); li.onclick = () => { if (places[e.at]) { const [x, y] = lot(places[e.at]); [cam.tx, cam.ty] = iso(x, y); bubble = { text: e.text, x, y, t: performance.now(), big: e.big }; } };
  log.prepend(li); while (log.children.length > 120) log.lastChild.remove();
}

// --- Playing ---
let playing = 0, pace = 1900;
async function start(m) {
  const turn = ++playing; mode = m; $("live").setAttribute("aria-pressed", m === "live"); $("day").setAttribute("aria-pressed", m === "day");
  $("clock").textContent = "Finding the town..."; moments = [];
  await loadState();
  const end = state.clock, target = m === "live" ? Math.min(end, Date.now() / 6e4 - late) : end, from = m === "live" ? Math.min(target, end) - 60 : end - 1440;
  const hs = await loadHours(from, end, true); if (turn !== playing) return; if (!hs.length) throw Error("no log yet");
  $("log").textContent = ""; lastDay = ""; begin(hs[0]);
  const all = hs.flatMap(h => h.list);
  late = 70; if (m === "live" && all.length && all[0].t > target) late = Date.now() / 6e4 - all[0].t;   // a brand new town: start at its first moment
  let k = 0;
  if (m === "live") { const due = all.filter(e => e.t <= target).length; while (k < due - 6) happen(all[k++], true); }
  moments = all.slice(k); pace = Math.max(300, Math.min(1900, 54e4 / (moments.length || 1)));   // a whole day takes about ten minutes
  if (!follow || !moments.length) fit(); $("num").textContent = count.toLocaleString("en-US"); nextAt = 0;
}
async function more() {                // look for new commits
  if (mode !== "live") return; const turn = playing, last = moments.length ? moments[moments.length - 1].t : clock;
  try { await loadState(); if (state.clock <= last) return; const hs = await loadHours(last, state.clock, true); if (turn === playing) moments.push(...hs.flatMap(h => h.list).filter(e => e.t > last)); } catch { /* try again next time */ }
}
setInterval(more, 5 * 6e4);
function play(now) {
  if (!moments.length || now < nextAt) return;
  const live = mode === "live", due = Date.now() / 6e4 - late, e = moments[0];
  if (live && e.t > due) return;
  moments.shift(); happen(e); nextAt = now + (live ? 5200 : e.big ? 4200 : pace);
  if (!moments.length && !live) start("live").catch(oops);
}
function oops(e) { console.warn(e); $("clock").textContent = "The town isn't answering. Trying again in a minute."; setTimeout(() => start("live").catch(oops), 6e4); }

// --- Drawing ---
const shade = (hex, f) => { const n = parseInt(hex.slice(1), 16), c = s => Math.max(0, Math.min(255, Math.round((n >> s & 255) * f))); return `rgb(${c(16)},${c(8)},${c(0)})`; };
const poly = (pts, c) => { g.fillStyle = c; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); };
const WALL = ["#f3e2c0", "#e9b9a0", "#c9d8b6", "#b9cfe0", "#efd07a", "#e6a3a3", "#cbbbe0", "#f1efe6"], ROOF = ["#b5463a", "#4d6b8a", "#5d7f56", "#8a5a3c", "#6b4f7a", "#2f5d62"];
let W, H, D, night = 0;
function box(x, y, a, b, h, z = 0) {   // corners of a box on the ground, a and b are half sizes in lots
  const q = (dx, dy, up) => { const [sx, sy] = iso(x + dx, y + dy); return [sx, sy - z - up]; };
  return { L: [q(-a, b, 0), q(a, b, 0), q(a, b, h), q(-a, b, h)], R: [q(a, b, 0), q(a, -b, 0), q(a, -b, h), q(a, b, h)], T: [q(-a, -b, h), q(a, -b, h), q(a, b, h), q(-a, b, h)], q };
}
const mix = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
function pane(f, u0, u1, v0, v1, c) { const at = (u, v) => mix(mix(f[0], f[1], u), mix(f[3], f[2], u), v); poly([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)], c); }
function tree(x, y, s, n) { const [sx, sy] = iso(x, y); g.fillStyle = "#6b4a30"; g.fillRect(sx - 2 * s, sy - 13 * s, 4 * s, 13 * s); for (const [dx, dy, r, c] of [[0, -24, 13, "#3f7d4a"], [-3, -28, 9, "#549a58"]]) { g.fillStyle = weather === "snow" ? shade("#e8f1f5", dy < -25 ? 1 : .82) : n % 3 === 1 ? shade("#d98a3a", c === "#549a58" ? 1.12 : .95) : c; g.beginPath(); g.arc(sx + dx * s, sy + dy * s, r * s, 0, 7); g.fill(); } }
function building(p, now) {
  const [x, y] = lot(p), n = p.look, wall = p.st === "burned" ? "#4a4441" : pick(WALL, n, 1), roof = p.st === "burned" ? "#2b2725" : pick(ROOF, n, 2), lit = (k) => p.st === "open" && night > .35 && hash(n + k, 5) < .62 ? "#ffd977" : night > .35 ? "#2b3550" : "#7fa9bf";
  if (p.k === "park" || p.k === "water") {
    if (p.k === "water") { const [sx, sy] = iso(x, y); g.fillStyle = "#c9b98b"; g.beginPath(); g.ellipse(sx, sy, 58, 30, 0, 0, 7); g.fill(); g.fillStyle = weather === "snow" ? "#cfe6ee" : "#3d8fb0"; g.beginPath(); g.ellipse(sx, sy, 52, 26, 0, 0, 7); g.fill(); g.strokeStyle = "#ffffff66"; g.lineWidth = 1.5; for (let i = 0; i < 2; i++) { const r = (now / 2600 + i / 2 + hash(n, 3)) % 1; g.globalAlpha = 1 - r; g.beginPath(); g.ellipse(sx - 14 + i * 26, sy + i * 6 - 3, 16 * r, 8 * r, 0, 0, 7); g.stroke(); } g.globalAlpha = 1; for (let i = 0; i < 2; i++) { const a = now / 5000 + i * 2.6 + n; const dx = sx + Math.cos(a) * 28, dy = sy + Math.sin(a) * 11; g.fillStyle = "#fff"; g.beginPath(); g.ellipse(dx, dy, 6, 4, 0, 0, 7); g.arc(dx + (Math.sin(a) < 0 ? 5 : -5), dy - 5, 3, 0, 7); g.fill(); } tree(x - .36, y - .3, .9, n); }
    else { for (let i = 0; i < 6; i++) tree(x - .34 + hash(n, i) * .68, y - .36 + i * .1, .75 + hash(n, i + 20) * .5, n + i); const b = box(x + .05, y + .3, .13, .03, 5, 3); poly(b.L, "#8a5a3c"); poly(b.T, "#a9714d"); }
    return 44;
  }
  if (p.st === "building") { const b = box(x, y, .3, .28, 34); poly(box(x, y, .32, .3, 4).T, "#b9ad97"); g.strokeStyle = "#c98a3a"; g.lineWidth = 2.5; for (const f of [b.L, b.R, b.T]) { g.beginPath(); f.forEach(([a, c], i) => i ? g.lineTo(a, c) : g.moveTo(a, c)); g.closePath(); g.stroke(); } return 44; }
  const home = p.k === "home", work = p.k === "work", fun = p.k === "fun", a = home ? .25 : .31, bb = home ? .24 : .27, h = home ? 30 : work ? 58 + hash(n, 7) * 16 : fun ? 46 : 34, b = box(x, y, a, bb, h);
  poly(b.L, wall); poly(b.R, shade(wall.startsWith("#") ? wall : "#aaaaaa", .78));
  const floors = work ? 3 : home ? 1 : 1, cols = home ? 2 : 3;
  for (let f = 0; f < floors; f++) for (let i = 0; i < cols; i++) { const v = (f + (work ? .35 : .45)) / floors, dv = (work ? .42 : .3) / floors; if (!(f === 0 && i === (cols >> 1) && !home)) pane(b.L, (i + .22) / cols, (i + .78) / cols, v, v + dv, lit(f * 9 + i)); pane(b.R, (i + .25) / cols, (i + .75) / cols, v, v + dv, lit(f * 9 + i + 50)); }
  pane(b.L, home ? .42 : .4, home ? .58 : .6, 0, home ? .5 : .5 / floors, shade(roof.startsWith("#") ? roof : "#555555", .8));
  let top = h;
  if (home) { const q = b.q, e = .05, r1 = iso(x - a - e, y), r2 = iso(x + a + e, y), up = h + 24, lo = h - 2; const k = (dx, dy) => q(dx, dy, lo); poly([k(a, bb), k(a, -bb), [r2[0] - 4, r2[1] - up + 1]], shade(wall.startsWith("#") ? wall : "#aaaaaa", .78)); poly([k(-a - e, bb + e), k(a + e, bb + e), [r2[0], r2[1] - up], [r1[0], r1[1] - up]], weather === "snow" ? "#f2f7fa" : roof); top = up; }
  else { poly(b.T, weather === "snow" ? "#eef5f8" : shade(wall.startsWith("#") ? wall : "#aaaaaa", 1.08)); const f = b.L;
    if (work) { const [fx0, fy0] = b.q(0, 0, h); g.strokeStyle = "#555"; g.lineWidth = 2; g.beginPath(); g.moveTo(fx0, fy0); g.lineTo(fx0, fy0 - 26); g.stroke(); const w = Math.sin(now / 300 + n) * 2; poly([[fx0, fy0 - 26], [fx0 + 17, fy0 - 23 + w], [fx0 + 17, fy0 - 14 + w], [fx0, fy0 - 16]], roof); top = h + 26; }
    else { const aw = p.k === "food" ? 6 : 1; for (let i = 0; i < aw; i++) { const l = mix(f[3], f[2], i / aw), r = mix(f[3], f[2], (i + 1) / aw); poly([[l[0], l[1] + h * .22], [r[0], r[1] + h * .22], [r[0] - 7, r[1] + h * .22 + 11], [l[0] - 7, l[1] + h * .22 + 11]], i % 2 ? "#fff" : roof); }
      if (fun) { const s = box(x, y + .1, .2, .02, 15, h); poly(s.L, "#23262e"); for (let i = 0; i < 6; i++) { g.fillStyle = (Math.floor(now / 350) + i) % 3 ? "#ffd34d" : "#ff6a5a"; const m = mix(mix(s.L[0], s.L[1], (i + .5) / 6), mix(s.L[3], s.L[2], (i + .5) / 6), .5); g.beginPath(); g.arc(m[0], m[1], 2.4, 0, 7); g.fill(); } top = h + 15; } } }
  return top;
}
function person(i, p, now) {
  const [sx, sy0] = iso(p.x, p.y), go = p.path.length > 0, sy = sy0 - (go ? Math.abs(Math.sin(now / 110 + p.look)) * 3 : Math.max(0, Math.sin(now / 900 + p.look)) * .8), s = i === "big-steve" ? .72 : i === "small-steve" ? 1.4 : .9 + hash(p.look, 3) * .25;
  g.fillStyle = "#0003"; g.beginPath(); g.ellipse(sx, sy0, 6 * s, 3 * s, 0, 0, 7); g.fill();
  const shirt = i === "claude" ? "#d9704a" : pick(["#d8453b", "#2f6fc4", "#2e9e6b", "#e8a92c", "#8b55b8", "#e06fa0", "#3a4350", "#37a6b0"], p.look, 4), skin = i === "claude" ? "#e5835c" : pick(["#f3cfae", "#d9a274", "#a8714a", "#7a4c31", "#ecc09a"], p.look, 5), hair = i === "pickles" ? "#e8362e" : pick(["#2b1d16", "#6b4226", "#c98f3e", "#8d8d92", "#a4442a", "#19191d"], p.look, 6);
  g.fillStyle = "#2b2f3a"; g.fillRect(sx - 3.6 * s, sy - 6 * s, 3 * s, 6 * s); g.fillRect(sx + .6 * s, sy - 6 * s, 3 * s, 6 * s);
  g.fillStyle = shirt; g.beginPath(); g.roundRect(sx - 5 * s, sy - 16 * s, 10 * s, 11 * s, 3 * s); g.fill();
  g.fillStyle = hair; g.beginPath(); g.arc(sx, sy - 21 * s, 5.4 * s, 0, 7); g.fill(); g.fillStyle = skin; g.beginPath(); g.arc(sx, sy - 19.6 * s, 4.7 * s, 0, 7); g.fill();
  g.fillStyle = "#1a1a1a"; g.fillRect(sx - 2.4 * s, sy - 20.6 * s, 1.4 * s, 1.8 * s); g.fillRect(sx + 1 * s, sy - 20.6 * s, 1.4 * s, 1.8 * s);
  p.sx = sx; p.sy = sy; p.s = s;
}
function effect(f, now) {
  const a = (now - f.t) / 1000, long = f.k === "fire" ? 14 : 8; if (a > long) return false;
  const [sx, sy] = iso(f.x, f.y), fade = Math.min(1, long - a), dot = (x, y, r, c, o = 1) => { g.globalAlpha = Math.max(0, o * fade); g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  for (let i = 0; i < 26; i++) {
    const h = hash(f.seed, i), h2 = hash(f.seed, i + 60), t = (a * (.35 + h * .4) + h2) % 1;
    if (f.k === "smoke" || (f.k === "fire" && i < 10)) dot(sx + (h - .5) * 50 + t * 26, sy - 40 - t * 110, 7 + t * 15, "#55524f", .55 * (1 - t));
    else if (f.k === "fire") dot(sx + (h - .5) * 66, sy - 14 - t * 58, 11 * (1 - t) + 2, i % 3 ? "#ff7a1e" : "#ffd34d", .95);
    else if (f.k === "party") { g.globalAlpha = fade; g.fillStyle = pick(["#ff5a5a", "#ffd34d", "#4fc3f7", "#7ed67a", "#e58af0"], i, 2); g.fillRect(sx + (h - .5) * 130, sy - 120 + t * 130, 4, 6); }
    else if (f.k === "fireworks") { const b = i % 3, r = ((a * .7 + b / 3) % 1), an = i * 2.4; dot(sx - 60 + b * 60 + Math.cos(an) * r * 46, sy - 170 + b * 18 + Math.sin(an) * r * 46, 3, ["#ff6a8a", "#ffe066", "#7ee0ff"][b], 1 - r); }
    else if (f.k === "splash") dot(sx + (h - .5) * 90 * (t + .3), sy - Math.sin(t * 3.1) * 46, 3.5, "#8fd3ec", .9);
    else if (f.k === "heart" && i < 7) { const x = sx + (h - .5) * 50 + Math.sin(a * 2 + i) * 4, y = sy - 40 - t * 70; g.globalAlpha = (1 - t) * fade; g.fillStyle = "#ef3f63"; g.beginPath(); g.arc(x - 3, y, 3.6, 0, 7); g.arc(x + 3, y, 3.6, 0, 7); g.moveTo(x - 6.4, y + 1.4); g.lineTo(x, y + 9); g.lineTo(x + 6.4, y + 1.4); g.fill(); }
    else if (f.k === "music" && i < 7) { const x = sx + (h - .5) * 60 + Math.sin(a * 3 + i) * 6, y = sy - 40 - t * 80; g.globalAlpha = (1 - t) * fade; g.fillStyle = "#20242c"; g.beginPath(); g.ellipse(x, y, 4.4, 3.4, -.4, 0, 7); g.fill(); g.fillRect(x + 3, y - 14, 1.8, 14); g.fillRect(x + 3, y - 14, 7, 3); }
  }
  g.globalAlpha = fade;
  if (f.k === "goose" || f.k === "raccoon") { const x = sx - 36 + Math.sin(a) * 12, y = sy + 38, w = f.k === "goose"; g.fillStyle = w ? "#fff" : "#6d7178"; g.beginPath(); g.ellipse(x, y - 9, 13, 8.5, 0, 0, 7); g.fill(); if (w) { g.fillRect(x + 7, y - 28, 5, 20); g.beginPath(); g.arc(x + 10, y - 29, 5, 0, 7); g.fill(); g.fillStyle = "#f08a1d"; g.beginPath(); g.moveTo(x + 14, y - 31); g.lineTo(x + 22, y - 28); g.lineTo(x + 14, y - 26); g.fill(); } else { g.beginPath(); g.arc(x + 12, y - 15, 7, 0, 7); g.fill(); g.fillStyle = "#22252b"; g.fillRect(x + 6, y - 18, 13, 4); g.fillRect(x - 22, y - 13, 12, 5); } g.fillStyle = "#111"; g.fillRect(x + 11, y - (w ? 31 : 17), 2, 2); }
  if (f.k === "ufo") { const y = sy - 175 + Math.sin(a * 2) * 6; g.globalAlpha = .28 * fade; poly([[sx - 16, y], [sx + 16, y], [sx + 62, sy], [sx - 62, sy]], "#b6ffd0"); g.globalAlpha = fade; g.fillStyle = "#9fd8ea"; g.beginPath(); g.arc(sx, y - 7, 15, 3.14, 0); g.fill(); g.fillStyle = "#7c8794"; g.beginPath(); g.ellipse(sx, y - 3, 38, 11, 0, 0, 7); g.fill(); for (let i = -2; i < 3; i++) dot(sx + i * 13, y, 2.6, Math.floor(a * 4 + i) % 2 ? "#ffe066" : "#ff6a5a"); }
  g.globalAlpha = 1; return true;
}
function label(t, x, y) { g.font = "700 11px 'Trebuchet MS',sans-serif"; const w = g.measureText(t).width + 12; g.fillStyle = "#0f6440"; g.beginPath(); g.roundRect(x - w / 2, y, w, 17, 4); g.fill(); g.fillStyle = "#fff"; g.textAlign = "center"; g.fillText(t, x, y + 12.5); }
function speech(b, now) {
  const a = now - b.t, hold = 11e3; if (a > hold) return; const z = cam.z, [wx, wy] = iso(b.x, b.y), p = b.first && people[b.first], X = (p ? p.sx : wx) * z + W / 2 - cam.x * z + shiftX(), Y = ((p ? p.sy - 34 * p.s : wy - 100) - cam.y) * z + H / 2 + shiftY();
  g.globalAlpha = Math.min(1, a / 200, (hold - a) / 500); g.font = `${b.big ? 700 : 400} 16px "Trebuchet MS",sans-serif`;
  const rows = [""]; for (const w of b.text.split(" ")) { const t = rows[rows.length - 1] + w + " "; if (g.measureText(t).width > Math.min(270, W - 50) && rows[rows.length - 1]) rows.push(w + " "); else rows[rows.length - 1] = t; }
  const w = Math.max(...rows.map(r => g.measureText(r).width)) + 24, h = rows.length * 21 + 18, right = W - (W > 760 ? 362 : 8), x = Math.max(8, Math.min(right - w, X - w / 2)), y = Math.max(96, Y - h - 14);
  g.fillStyle = b.big ? "#f7c531" : "#fff"; g.shadowColor = "#0006"; g.shadowBlur = 12; g.beginPath(); g.roundRect(x, y, w, h, 10); g.fill(); g.shadowBlur = 0; const tx = Math.max(x + 16, Math.min(x + w - 16, X)); poly([[tx - 8, y + h - 1], [tx + 8, y + h - 1], [tx, y + h + 11]], b.big ? "#f7c531" : "#fff");
  g.fillStyle = "#1c211e"; g.textAlign = "left"; rows.forEach((r, i) => g.fillText(r, x + 12, y + 25 + i * 21)); g.globalAlpha = 1;
}
const shiftX = () => W > 760 ? -170 : 0, shiftY = () => W > 760 ? 30 : -H * .18;
function size() { D = Math.min(2, devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * D; cv.height = H * D; if (!cam.set) cam.z = W > 760 ? 1.15 : .85; }
function fit() { cam.tx = cam.x = 0; cam.ty = cam.y = 0; }
addEventListener("resize", size); size();
let prev = 0, clockAt = 0;
function frame(now) {
  requestAnimationFrame(frame); const dt = Math.min(.05, (now - prev) / 1000); prev = now; play(now);
  const m = clock ? clock : Date.now() / 6e4, hm = +timeOf(m, { hour: "2-digit", hourCycle: "h23" }) + (m % 60) / 60;
  const want = hm < 5.5 || hm > 21 ? 1 : hm < 7.5 ? (7.5 - hm) / 2 : hm > 18.5 ? (hm - 18.5) / 2.5 : 0; night += (want - night) * Math.min(1, dt * 1.5); dark += ((now < darkUntil ? 1 : 0) - dark) * Math.min(1, dt * 2);
  if (now - clockAt > 500 && clock) { clockAt = now; $("clock").textContent = `${timeOf(clock, { weekday: "long", hour: "numeric", minute: "2-digit" })}, ${{ clear: night > .5 ? "clear night" : "sunny", clouds: "cloudy", rain: "raining", snow: "snowing", fog: "foggy" }[weather]}`; }
  const k = still ? 1 : 1 - Math.exp(-dt * 2.2); if (!drag) { cam.x += (cam.tx - cam.x) * k; cam.y += (cam.ty - cam.y) * k; }
  g.setTransform(D, 0, 0, D, 0, 0); const snow = weather === "snow", grey = weather !== "clear" && !snow;
  g.fillStyle = snow ? "#dfeaf0" : grey ? "#7f9a72" : "#8fbc6c"; g.fillRect(0, 0, W, H);
  g.translate(W / 2 + shiftX(), H / 2 + shiftY()); g.scale(cam.z, cam.z); g.translate(-cam.x, -cam.y);
  const ps = Object.entries(places), far = Math.max(2, ...ps.map(([, p]) => Math.max(...lot(p).map(Math.abs)))) + .5;
  g.lineCap = "round"; for (const [w, c] of [[21, snow ? "#b9c6ce" : "#d8d3c4"], [16, snow ? "#8d99a3" : "#6a6d74"]]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); for (let i = -far; i <= far; i++) { g.moveTo(...iso(i, -far)); g.lineTo(...iso(i, far)); g.moveTo(...iso(-far, i)); g.lineTo(...iso(far, i)); } g.stroke(); }
  g.strokeStyle = "#f2e6a8"; g.lineWidth = 1.4; g.setLineDash([9, 11]); g.beginPath(); for (let i = -far; i <= far; i++) { g.moveTo(...iso(i, -far)); g.lineTo(...iso(i, far)); g.moveTo(...iso(-far, i)); g.lineTo(...iso(far, i)); } g.stroke(); g.setLineDash([]);
  const items = [], used = new Set(ps.map(([, p]) => p.lot % LOTS.length));
  LOTS.forEach(([x, y], i) => { if (!used.has(i) && Math.max(Math.abs(x), Math.abs(y)) < far + 2) for (let t = 0; t < 3; t++) if (hash(i, t) < .6) items.push([x + y - .25 + t * .2, () => tree(x - .28 + hash(i, t + 5) * .56, y - .25 + t * .2, .8 + hash(i, t + 9) * .5, i + t)]); });
  for (const [, p] of ps) { const [x, y] = lot(p); items.push([x + y, () => { p.top = building(p, now); }]); }
  for (const [i, p] of Object.entries(people)) {
    let move = dt * (p.path.length > 2 ? 1.5 : .9); while (move > 0 && p.path.length) { const [tx, ty] = p.path[0], d = Math.hypot(tx - p.x, ty - p.y); if (d <= move) { [p.x, p.y] = p.path.shift(); move -= d; } else { p.x += (tx - p.x) / d * move; p.y += (ty - p.y) / d * move; move = 0; } }
    p.in = !p.path.length && places[p.at] && places[p.at].k === "home" && (night > .5 || hash(p.look, 8) < .5); if (!p.in || (bubble && bubble.first === i && now - bubble.t < 11e3)) items.push([p.x + p.y, () => person(i, p, now)]);
  }
  items.sort((a, b) => a[0] - b[0]).forEach(i => i[1]());
  const cut = night * .5 + dark * .3; if (cut > .01) { g.save(); g.setTransform(D, 0, 0, D, 0, 0); g.globalCompositeOperation = "multiply"; g.fillStyle = `rgba(28,38,92,${Math.min(.86, cut * 1.25)})`; g.fillRect(0, 0, W, H); g.restore();
    if (dark < .5) { g.globalCompositeOperation = "lighter"; for (const [, p] of ps) if (p.st === "open") { const [x, y] = lot(p), [sx, sy] = iso(x + .1, y + .42), r = p.k === "park" || p.k === "water" ? 34 : 62, gr = g.createRadialGradient(sx, sy, 0, sx, sy, r); gr.addColorStop(0, `rgba(255,196,96,${.42 * night})`); gr.addColorStop(1, "rgba(255,196,96,0)"); g.fillStyle = gr; g.fillRect(sx - r, sy - r, 2 * r, 2 * r); } g.globalCompositeOperation = "source-over"; } }
  fx = fx.filter(f => effect(f, now)); if (cam.z > .55) for (const [, p] of ps) { const [sx, sy] = iso(...lot(p)); label(p.n, sx, sy - (p.top || 44) - 20 - (p.k === "home" ? 2 : 0)); }
  g.setTransform(D, 0, 0, D, 0, 0);
  if (weather === "rain" || snow) { g.strokeStyle = g.fillStyle = snow ? "#ffffffdd" : "#cfe4f199"; g.lineWidth = 1.2; g.beginPath(); for (let i = 0; i < 130; i++) { const s = snow ? 60 + hash(i, 2) * 50 : 620, x = (hash(i, 1) * W + (snow ? Math.sin(now / 900 + i) * 14 : -now * .06)) % W, y = (hash(i, 3) * H + (still ? 0 : now / 1000 * s)) % H; if (snow) { g.moveTo(x, y); g.arc(x, y, 1.6 + hash(i, 4) * 1.6, 0, 7); } else { g.moveTo(x, y); g.lineTo(x - 3, y + 14); } } snow ? g.fill() : g.stroke(); }
  if (weather === "fog") { const f = g.createLinearGradient(0, 0, 0, H); const c = night > .5 ? "120,134,160" : "230,236,239"; f.addColorStop(0, `rgba(${c},.62)`); f.addColorStop(1, `rgba(${c},.16)`); g.fillStyle = f; g.fillRect(0, 0, W, H); }
  if (bubble) speech(bubble, now);
}

// --- Touching things ---
let drag = null; const fingers = new Map();
cv.onpointerdown = e => { cv.setPointerCapture(e.pointerId); fingers.set(e.pointerId, e); drag = { x: e.clientX, y: e.clientY, cx: cam.x, cy: cam.y, moved: false }; };
cv.onpointermove = e => {
  if (!drag || !fingers.has(e.pointerId)) return; const old = [...fingers.values()]; fingers.set(e.pointerId, e); const f = [...fingers.values()];
  if (f.length === 2) { const d = a => Math.hypot(a[0].clientX - a[1].clientX, a[0].clientY - a[1].clientY); zoom(d(f) / (d(old) || 1)); drag.moved = true; return; }
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (Math.hypot(dx, dy) > 6) { drag.moved = true; setFollow(false); }
  if (drag.moved) { cam.x = cam.tx = drag.cx - dx / cam.z; cam.y = cam.ty = drag.cy - dy / cam.z; }
};
cv.onpointerup = cv.onpointercancel = e => { const d = drag; fingers.delete(e.pointerId); drag = null; if (d && !d.moved && e.type === "pointerup") tap(e.clientX, e.clientY); };
const zoom = f => { cam.z = Math.max(.35, Math.min(2.6, cam.z * f)); cam.set = true; };
cv.addEventListener("wheel", e => { e.preventDefault(); zoom(Math.exp(-e.deltaY * .0012)); }, { passive: false });
addEventListener("keydown", e => { if (e.key === "+" || e.key === "=") zoom(1.15); if (e.key === "-") zoom(.87); if (e.key === "Escape") $("card").hidden = true; const m = { ArrowLeft: [-70, 0], ArrowRight: [70, 0], ArrowUp: [0, -50], ArrowDown: [0, 50] }[e.key]; if (m && !e.target.closest("#log")) { setFollow(false); cam.tx += m[0] / cam.z; cam.ty += m[1] / cam.z; } });
function setFollow(v) { follow = v; $("follow").setAttribute("aria-pressed", v); }
function tap(X, Y) {
  const x = (X - W / 2 - shiftX()) / cam.z + cam.x, y = (Y - H / 2 - shiftY()) / cam.z + cam.y;
  const who = Object.entries(people).filter(([, p]) => !p.in && p.sx !== undefined).map(([i, p]) => [Math.hypot(p.sx - x, p.sy - 13 - y), i]).sort((a, b) => a[0] - b[0])[0];
  if (who && who[0] < 18) return card(who[1]);
  const pl = Object.entries(places).map(([i, p]) => { const [sx, sy] = iso(...lot(p)); return [Math.hypot((sx - x) * .8, sy - 12 - y), i]; }).sort((a, b) => a[0] - b[0])[0];
  if (pl && pl[0] < 52) cardPlace(pl[1]); else $("card").hidden = true;
}
function show(title, rows) {
  const c = $("card"); c.textContent = ""; const h = document.createElement("h2"), dl = document.createElement("dl"), b = document.createElement("button"); h.textContent = title; b.textContent = "Close"; b.onclick = () => { c.hidden = true; };
  for (const [k, v] of rows) if (v) { const a = document.createElement("dt"), d = document.createElement("dd"); a.textContent = k; d.textContent = v; dl.append(a, d); } c.append(h, dl, b); c.hidden = false;
}
function card(i) {
  const p = state.people[i], n = k => state.people[k]?.n; if (!p) return show(people[i].n, [["Now", "somewhere past the hill"]]);
  const f = Object.entries(state.friends).filter(([k]) => k.split("|").includes(i)).map(([k, v]) => [v, k.split("|").find(x => x !== i)]).sort((a, b) => b[0] - a[0]);
  show(p.n, [["Job", p.job], ["Known for", p.trait], ["At", places[people[i].at]?.n], ["Money", `$${p.money}`], ["Carrying", p.has.join(", ")], ["Married to", n(p.with)], ["Best friend", f[0] && f[0][0] > 4 ? n(f[0][1]) : ""], ["Not a fan of", f.length && f[f.length - 1][0] < -4 ? n(f[f.length - 1][1]) : ""], ["Mayor", state.mayor === i ? "yes, somehow" : ""]]);
}
function cardPlace(i) { const p = places[i], in_ = Object.values(people).filter(q => q.at === i).map(q => q.n); show(p.n, [["Right now", { open: "open", burned: "burned down", building: "being built" }[p.st]], ["Here", in_.join(", ") || "nobody"]]); }
$("live").onclick = () => start("live").catch(oops); $("day").onclick = () => start("day").catch(oops);
$("follow").onclick = () => setFollow(!follow);
start("live").catch(oops); requestAnimationFrame(frame);
