"""World 9 v2 engine: attic lamps and a flashlight beam.

% = shadow: solid darkness, except where light falls on it.
L = a lamp on the attic's circuit; J = a night light, lit whenever the circuit is off.  Touch any lamp to pull
    its cord: every lamp in the attic is on one circuit, so the L lamps and the J lamps swap.  A lit lamp melts
    the shadow within a few tiles of it.
With the flashlight (5) your own light melts shadow too, but only where you point it: a few tiles ahead of you,
the shadow you are touching, and straight down while you hold down."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

patch(CORE, [
 ("  ZIP_V: 5.5,", "  LAMP_R: 4.5, BEAM_LEN: 4, BEAM_DOWN: 3,\n  ZIP_V: 5.5,"),
 # lamps in the map
 ("        else if (c === 'T') ents.push({ k: 'tap', id: tapN++, x: px + 2, y: py + 2, w: 12, h: 14, room: ri });\n",
  "        else if (c === 'T') ents.push({ k: 'tap', id: tapN++, x: px + 2, y: py + 2, w: 12, h: 14, room: ri });\n"
  "        else if (c === 'L' || c === 'J') ents.push({ k: 'lamp', id: lampN++, night: c === 'J', x: px + 2, y: py, w: 12, h: 16, room: ri });\n"),
 ("tankN = 0, tapN = 0, start = null;", "tankN = 0, tapN = 0, lampN = 0, start = null;"),
 ("  // bath taps: the cells of tap water in each room\n",
  "  // attic lamps: which shadow each kind of lamp melts (the circuit on lights L lamps, off lights J lamps)\n"
  "  let litOn = null, litOff = null;\n"
  "  if (lampN) {\n"
  "    litOn = new Uint8Array(W * H); litOff = new Uint8Array(W * H);\n"
  "    const R = PH.LAMP_R * T;\n"
  "    for (const e of ents) if (e.k === 'lamp') {\n"
  "      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, m = e.night ? litOff : litOn;\n"
  "      for (let ty = Math.max(0, Math.floor((cy - R) / T)); ty <= Math.min(H - 1, Math.floor((cy + R) / T)); ty++)\n"
  "        for (let tx = Math.max(0, Math.floor((cx - R) / T)); tx <= Math.min(W - 1, Math.floor((cx + R) / T)); tx++)\n"
  "          if (Math.hypot(tx * T + T / 2 - cx, ty * T + T / 2 - cy) <= R) m[ty * W + tx] = 1;\n"
  "    }\n"
  "  }\n"
  "  // bath taps: the cells of tap water in each room\n"),
 ("tankN, tapN, tapCells, tapsGlobal:", "tankN, tapN, lampN, litOn, litOff, tapCells, tapsGlobal:"),
 ("    taps: new Array(world.rooms.length).fill(0),\n", "    taps: new Array(world.rooms.length).fill(0), lamps: 0, beam: null,\n"),
 ("    if (Array.isArray(d.taps)) for", "    s.lamps = d.lamps ? 1 : 0;\n    if (Array.isArray(d.taps)) for"),
 ("done: s.done, taps: s.taps.slice() };", "done: s.done, taps: s.taps.slice(), lamps: s.lamps };"),
 # shadow is solid wherever no light falls on it
 ("  if (ty >= w.H) return TL.EMPTY;\n  return s.tiles[ty * w.W + tx];\n}\n",
  "  if (ty >= w.H) return TL.EMPTY;\n"
  "  const i = ty * w.W + tx, c = s.tiles[i];\n"
  "  if (c === TL.SHADOW && litAt(s, tx, ty, i)) return TL.EMPTY; // light melts darkness\n"
  "  return c;\n"
  "}\n"
  "/* is this shadow cell lit, by the attic lamps or by your flashlight? */\n"
  "function litAt(s, tx, ty, i) {\n"
  "  const w = s.world;\n"
  "  if (w.litOn && (s.lamps ? w.litOn[i] : w.litOff[i])) return true;\n"
  "  const b = s.beam;\n"
  "  if (!b) return false;\n"
  "  for (const r of b) if (tx >= r[0] && tx <= r[1] && ty >= r[2] && ty <= r[3]) return true;\n"
  "  return false;\n"
  "}\n"
  "/* the flashlight: what you touch, a few tiles ahead of you, and (holding down) below your feet */\n"
  "function beamOf(s, down) {\n"
  "  const p = s.p, tx0 = Math.floor(p.x / T), tx1 = Math.floor((p.x + p.w - 0.001) / T), ty0 = Math.floor(p.y / T), ty1 = Math.floor((p.y + p.h - 0.001) / T);\n"
  "  const out = [[tx0, tx1, ty0, ty1]];\n"
  "  if (p.face > 0) out.push([tx1 + 1, tx1 + PH.BEAM_LEN, ty0, ty1]); else out.push([tx0 - PH.BEAM_LEN, tx0 - 1, ty0, ty1]);\n"
  "  if (down) { const fy = Math.floor((p.y + p.h + 0.5) / T); out.push([tx0, tx1, fy, fy + PH.BEAM_DOWN - 1]); }\n"
  "  return out;\n"
  "}\n"),
 ("  if (c === TL.SHADOW) return !s.powers.flashlight; // darkness is a wall until your light melts it\n",
  "  if (c === TL.SHADOW) return true; // darkness is a wall wherever no light falls on it\n"),
 # the beam is worked out at the start of every tick, before you move
 ("  const g = w.noAir && s.layer === 1 ? -1 : 1; p.gf = g; // moon boots: gravity points up while flipped\n",
  "  const g = w.noAir && s.layer === 1 ? -1 : 1; p.gf = g; // moon boots: gravity points up while flipped\n"
  "  s.beam = s.powers.flashlight && !s.noBeam ? beamOf(s, inp.down) : null;\n"),
 # pulling a lamp cord switches the whole circuit
 ("  let atTap = null;\n", "  let atTap = null, atLamp = null;\n"),
 ("    if (e.k === 'tap') {\n",
  "    if (e.k === 'lamp') {\n"
  "      atLamp = e;\n"
  "      if (p.lampLock !== e) {\n"
  "        p.lampLock = e; s.lamps ^= 1; ev(s, 'lamp', { id: e.id, on: s.lamps });\n"
  "        if (rectSolid(s, p.x, p.y, p.w, p.h) && !liftOut(s)) { p.x = p.safeX; p.y = p.safeY; p.vx = p.vy = 0; liftOut(s); } // darkness closing in pushes you out\n"
  "      }\n"
  "      continue;\n"
  "    }\n"
  "    if (e.k === 'tap') {\n"),
 ("  if (!atTap) p.tapLock = null;\n", "  if (!atTap) p.tapLock = null;\n  if (!atLamp) p.lampLock = null;\n"),
 ("respawn, tryFlip, applyTaps };", "respawn, tryFlip, applyTaps, litAt };"),
 ("  { id: 'attic', name: 'The Attic', rooms: ROOMS9 },", "  { id: 'attic', name: 'The Attic', rooms: ROOMS9, rev: 2 },"),
])
print('ok')
