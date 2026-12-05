"""World 10 engine: snow globes swap the weather.  X = pond water (ice while it snows, water while the sun is out),
K = icicles and snow (ice while it snows, gone while the sun is out), Q = snow globe (touch it to swap the weather)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'
src = open(CORE).read()
if 'FROST: 24' in src:
    print('already applied'); sys.exit(0)

patch(CORE, [
    ("WON: 22, WOFF: 23 };", "WON: 22, WOFF: 23, FROST: 24, ICICLE: 25 };"),
    ("'Y': 22, 'Z': 23 };", "'Y': 22, 'Z': 23, 'X': 24, 'K': 25 };"),
    ("tapN = 0, lampN = 0, start = null;", "tapN = 0, lampN = 0, globeN = 0, start = null;"),
    ("        else if (POT_OF[c]) ents.push(",
     "        else if (c === 'Q') ents.push({ k: 'globe', id: globeN++, x: px + 2, y: py + 1, w: 12, h: 15, room: ri });\n"
     "        else if (POT_OF[c]) ents.push("),
    ("const WET = [TL.WATER, TL.WON, TL.WOFF],", "const WET = [TL.WATER, TL.WON, TL.WOFF, TL.FROST, TL.ICICLE],"),
    ("  const bolts = ents.filter(e => e.k === 'bolt'), doors = ents.filter(e => e.k === 'door');",
     "  // snow day: the cells that change with the weather\n"
     "  const frostCells = [], frostAt = new Uint8Array(W * H);\n"
     "  for (let i = 0; i < tiles.length; i++) if (tiles[i] === TL.FROST || tiles[i] === TL.ICICLE) { frostCells.push(i); frostAt[i] = 1; }\n"
     "  const bolts = ents.filter(e => e.k === 'bolt'), doors = ents.filter(e => e.k === 'door');"),
    ("lampN, litOn, litOff, tapCells,", "lampN, globeN, frostCells, frostAt, litOn, litOff, tapCells,"),
    ("lamps: 0, beam: null,\n", "lamps: 0, beam: null, thaw: 0,\n"),
    ("  for (let ri = 0; ri < world.rooms.length; ri++) applyTaps(s, ri);\n  if (save) applySave(s, save);",
     "  for (let ri = 0; ri < world.rooms.length; ri++) applyTaps(s, ri);\n  applyFrost(s);\n  if (save) applySave(s, save);"),
    ("    s.lamps = d.lamps ? 1 : 0;\n", "    s.lamps = d.lamps ? 1 : 0;\n    s.thaw = d.thaw ? 1 : 0; applyFrost(s);\n"),
    ("taps: s.taps.slice(), lamps: s.lamps };", "taps: s.taps.slice(), lamps: s.lamps, thaw: s.thaw };"),
    ("/* until you can swim, water is solid: if it rises around you, it carries you up to its surface */",
     "/* snow day: while it snows (thaw 0) pond water is ice and icicles hang; while the sun is out the ice is water and the icicles are gone */\n"
     "function applyFrost(s) {\n"
     "  const w = s.world;\n"
     "  if (!w.frostCells) return;\n"
     "  for (const i of w.frostCells) s.tiles[i] = w.tiles[i] === TL.FROST ? (s.thaw ? TL.WATER : TL.ICE) : (s.thaw ? TL.EMPTY : TL.ICE);\n"
     "}\n"
     "/* the weather froze around you: rise up through the new ice to the top of it (never up through rock) */\n"
     "function frostOut(s) {\n"
     "  const p = s.p;\n"
     "  for (let n = 1; n <= 12 * T; n++) {\n"
     "    const y = p.y - n;\n"
     "    if (!rectSolid(s, p.x, y, p.w, p.h)) { p.y = y; p.vy = 0; p.onGround = false; ev(s, 'lift', n); return true; }\n"
     "    const tx0 = Math.floor(p.x / T), tx1 = Math.floor((p.x + p.w - 0.001) / T), ty0 = Math.floor(y / T), ty1 = Math.floor((y + p.h - 0.001) / T);\n"
     "    for (let ty = ty0; ty <= ty1; ty++) for (let tx = tx0; tx <= tx1; tx++) { const c = tileAt(s, tx, ty); if (c !== TL.ICE && solidCode(s, c)) return false; }\n"
     "  }\n"
     "  return false;\n"
     "}\n"
     "/* until you can swim, water is solid: if it rises around you, it carries you up to its surface */"),
    ("  let atTap = null, atLamp = null;", "  let atTap = null, atLamp = null, atGlobe = null;"),
    ("    if (e.k === 'tap') {\n      atTap = e;",
     "    if (e.k === 'globe') {\n"
     "      atGlobe = e;\n"
     "      if (p.globeLock !== e) {\n"
     "        p.globeLock = e; s.thaw ^= 1; applyFrost(s); ev(s, 'globe', { id: e.id, thaw: s.thaw });\n"
     "        if (rectSolid(s, p.x, p.y, p.w, p.h) && !frostOut(s)) { p.x = p.safeX; p.y = p.safeY; p.vx = p.vy = 0; liftOut(s); } // frozen in: up through the ice, or back to safety\n"
     "      }\n"
     "      continue;\n"
     "    }\n"
     "    if (e.k === 'tap') {\n      atTap = e;"),
    ("  if (atLamp) p.lampAway = 0; else if (p.lampLock && ++p.lampAway > 20) p.lampLock = null;",
     "  if (atLamp) p.lampAway = 0; else if (p.lampLock && ++p.lampAway > 20) p.lampLock = null;\n"
     "  if (atGlobe) p.globeAway = 0; else if (p.globeLock && ++p.globeAway > 20) p.globeLock = null;"),
    # ice that comes and goes with the weather is never a safe spot to come back to
    ("  const ok = c => c === TL.SOLID || c === TL.ONEWAY",
     "  const fa = s.world.frostAt;\n"
     "  if (fa && (fa[by * s.world.W + Math.floor(p.x / T)] || fa[by * s.world.W + Math.floor((p.x + p.w - 0.001) / T)])) return;\n"
     "  const ok = c => c === TL.SOLID || c === TL.ONEWAY"),
    ("  { id: 'snow', name: 'Snow Day', rooms: ROOMS10 },", "  { id: 'snow', name: 'Snow Day', rooms: ROOMS10, rev: 2, fillEnts: true },"),
])
print('ok')
