"""World 8 v2 engine: bath taps.

T = a tap.  Touch it to turn it (on <-> off).  Every tap in a room turns the same water:
  Y = water while the room's taps are on (empty while off)
  Z = water while the room's taps are off (empty while on)
so one tap can fill a tub, drain one, or pour one tub into another.  Until you have the snorkel, water holds
you up like a floor, so water rising around you lifts you to its surface.  The taps stay as you left them,
and are saved."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

patch(CORE, [
 ("FANL: 18, FANR: 19, GUP: 20, GDN: 21 };", "FANL: 18, FANR: 19, GUP: 20, GDN: 21, WON: 22, WOFF: 23 };"),
 ("'U': 20, 'D': 21 };", "'U': 20, 'D': 21, 'Y': 22, 'Z': 23 };"),
 ("  const ents = []; let scrapN = 0, bookN = 0, tankN = 0, start = null;\n",
  "  const ents = []; let scrapN = 0, bookN = 0, tankN = 0, tapN = 0, start = null;\n"),
 ("        else if (c === 'H') ents.push({ k: 'tank', id: tankN++, x: px + 2, y: py + 1, w: 12, h: 14, room: ri });\n",
  "        else if (c === 'H') ents.push({ k: 'tank', id: tankN++, x: px + 2, y: py + 1, w: 12, h: 14, room: ri });\n"
  "        else if (c === 'T') ents.push({ k: 'tap', id: tapN++, x: px + 2, y: py + 2, w: 12, h: 14, room: ri });\n"),
 ("  const byRoom = rooms.map((_, ri) => ents.filter(e => e.room === ri));\n",
  "  const byRoom = rooms.map((_, ri) => ents.filter(e => e.room === ri));\n"
  "  // bath taps: the cells of tap water in each room\n"
  "  const tapCells = rooms.map(() => []);\n"
  "  for (let i = 0; i < tiles.length; i++) if (tiles[i] === TL.WON || tiles[i] === TL.WOFF) tapCells[cellRoom[Math.floor(Math.floor(i / W) / RH) * GW + Math.floor((i % W) / RW)]].push(i);\n"),
 ("  return { W, H, GW, GH, tiles, cellRoom, rooms, ents, byRoom, bolts, doors, start, scrapN, bookN, tankN, noAir:",
  "  return { W, H, GW, GH, tiles, cellRoom, rooms, ents, byRoom, bolts, doors, start, scrapN, bookN, tankN, tapN, tapCells, noAir:"),
 ("    frame: 0, time: 0, deaths: 0, events: [], plats: [], enemies: [], room: -1, tankT: new Array(world.tankN || 0).fill(0),\n",
  "    frame: 0, time: 0, deaths: 0, events: [], plats: [], enemies: [], room: -1, tankT: new Array(world.tankN || 0).fill(0),\n"
  "    taps: new Array(world.rooms.length).fill(0),\n"),
 ("  if (save) applySave(s, save);\n  if (powers) for (const k of ALL_POWERS) s.powers[k] = !!powers[k];\n",
  "  for (let ri = 0; ri < world.rooms.length; ri++) applyTaps(s, ri);\n"
  "  if (save) applySave(s, save);\n  if (powers) for (const k of ALL_POWERS) s.powers[k] = !!powers[k];\n"),
 ("    s.done = !!d.done;\n",
  "    s.done = !!d.done;\n"
  "    if (Array.isArray(d.taps)) for (let ri = 0; ri < s.taps.length; ri++) { s.taps[ri] = d.taps[ri] ? 1 : 0; applyTaps(s, ri); }\n"),
 ("    explored: [...s.explored], time: s.time, deaths: s.deaths, done: s.done };\n",
  "    explored: [...s.explored], time: s.time, deaths: s.deaths, done: s.done, taps: s.taps.slice() };\n"),
 ("function scrapCount(s) {",
  "/* bath taps: set a room's tap water to match its taps (Y is water while on, Z while off) */\n"
  "function applyTaps(s, ri) {\n"
  "  const w = s.world, on = !!s.taps[ri];\n"
  "  for (const i of (w.tapCells && w.tapCells[ri]) || []) s.tiles[i] = (w.tiles[i] === TL.WON) === on ? TL.WATER : TL.EMPTY;\n"
  "}\n"
  "/* until you can swim, water is solid: if it rises around you, it carries you up to its surface */\n"
  "function liftOut(s) {\n"
  "  const p = s.p;\n"
  "  if (!rectSolid(s, p.x, p.y, p.w, p.h)) return true;\n"
  "  for (let n = 1; n <= 12 * T; n++) if (!rectSolid(s, p.x, p.y - n, p.w, p.h)) { p.y -= n; p.vy = 0; ev(s, 'lift', n); return true; }\n"
  "  return false;\n"
  "}\n"
  "function scrapCount(s) {"),
 # respawning or coming back from a hazard into water that has risen since: float up out of it
 ("  s.plats.length = 0; s.room = -1; trackRoom(s);\n}\n",
  "  if (!s.powers.snorkel) liftOut(s);\n  s.plats.length = 0; s.room = -1; trackRoom(s);\n}\n"),
 ("p.x = p.safeX; p.y = p.safeY; p.vx = p.vy = 0; p.dashT = 0; p.kb = 0; s.plats.length = 0; trackRoom(s); ev(s, 'return'); }\n",
  "p.x = p.safeX; p.y = p.safeY; p.vx = p.vy = 0; p.dashT = 0; p.kb = 0; s.plats.length = 0; if (!s.powers.snorkel) liftOut(s); trackRoom(s); ev(s, 'return'); }\n"),
 # touching a tap turns it (once per touch)
 ("  // pickups\n  for (const e of w.byRoom[s.room] || []) {\n    if (!hit(pr, e)) continue;\n",
  "  // pickups\n  let atTap = null;\n  for (const e of w.byRoom[s.room] || []) {\n    if (!hit(pr, e)) continue;\n"
  "    if (e.k === 'tap') {\n"
  "      atTap = e;\n"
  "      if (p.tapLock !== e) {\n"
  "        p.tapLock = e; s.taps[e.room] ^= 1; applyTaps(s, e.room); ev(s, 'tap', { id: e.id, on: s.taps[e.room] });\n"
  "        if (!s.powers.snorkel && !liftOut(s)) { p.x = p.safeX; p.y = p.safeY; p.vx = p.vy = 0; liftOut(s); }\n"
  "      }\n"
  "      continue;\n"
  "    }\n"),
 ("  useDoors(s);\n  trackRoom(s);\n}\n",
  "  if (!atTap) p.tapLock = null;\n  useDoors(s);\n  trackRoom(s);\n}\n"),
 ("tileAt, solidCode, rectSolid, overlapsCode, respawn, tryFlip };", "tileAt, solidCode, rectSolid, overlapsCode, respawn, tryFlip, applyTaps };"),
 ("  { id: 'bath', name: 'Bath Time', rooms: ROOMS8 },", "  { id: 'bath', name: 'Bath Time', rooms: ROOMS8, rev: 2 },"),
])
print('ok')
