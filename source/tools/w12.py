"""World 12: Outer Space (the finale).  The moon boots (8): press Flip while standing to flip gravity, then you fall up and
walk on ceilings.  There is no air in space, so the paper airplane and the balloon do nothing.  ! = spikes hanging down."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

R = [
room('launchpad', 'The Launch Pad', 'launchpad', 1, 2, 1, 1, [
 '##############..==##',
 '#..................#',
 '#.............====.#',
 '#..................#',
 '#.............====.#',
 '#..*...............#',
 '#.###.........====.#',
 '#..................#',
 '.......##.....====..',
 '.@.....##..k........',
 '####################',
 '####################']),
room('craters', 'Crater Field', 'craters', 0, 2, 1, 1, [
 '###==..#############',
 '#..................#',
 '#..====............#',
 '#..................#',
 '#..====............#',
 '#..................#',
 '#..====.......*....#',
 '#............###...#',
 '#..====.....#####...',
 '#...................',
 '####...####.....####',
 '####################']),
room('moonbase', 'Moon Base', 'moonbase', 2, 2, 1, 1, [
 '#####==..###########',
 '#..................#',
 '#....====..........#',
 '#............*.....#',
 '#....====...###....#',
 '#..........#####...#',
 '#....====.#######..#',
 '#.........#######..#',
 '.....====.#######...',
 '..........#######...',
 '####################',
 '####################']),
room('comet', 'Comet Tail', 'comet', 3, 2, 1, 1, [
 '####====############',
 '#..................#',
 '#...====...........#',
 '#..................#',
 '#...====...........#',
 '#..............*...#',
 '#...====......###..#',
 '#..................#',
 '....====...====....#',
 '...........^^...c..#',
 '####################',
 '####################']),
room('asteroids', 'Asteroid Belt', 'asteroids', 0, 1, 1, 1, [
 '####################',
 '#..................#',
 '#.........8........#',
 '#.......####.......#',
 '#...........====...#',
 '#..................#',
 '#......====........#',
 '#..................#',
 '#...........====....',
 '#.........c.........',
 '###....#############',
 '###....#############']),
room('capsule', 'The Space Capsule', 'capsule', 1, 1, 1, 1, [
 '#######G...G########',
 '#######G...G########',
 '#######G...G########',
 '#######G...G########',
 '#......G...G.......#',
 '#......G...G.......#',
 '#......G...G.......#',
 '#......G...G.......#',
 '....................',
 '....c...k...........',
 '##############....##',
 '##############....##']),
room('satellite', 'The Satellite', 'satellite', 2, 1, 1, 1, [
 '####################',
 '#..................#',
 '#...h..............#',
 '#..................#',
 '#.....====.........#',
 '#..................#',
 '#..========....##..#',
 '#..................#',
 '.............o......',
 '....................',
 '#####....###########',
 '#####....###########']),
room('stars', 'Among the Stars', 'stars', 3, 0, 1, 2, [
 '####################',
 '#....*.............#',
 '#..................#',
 '#..................#',
 '#.......######.....#',
 '#..........*.......#',
 '#..................#',
 '#..................#',
 '...................#',
 '...k...............#',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '###############G...G',
 '#..................G',
 '#..................G',
 '...................G',
 '..........k........G',
 '####....###########G',
 '####....###########G']),
room('ringplanet', 'The Ringed Planet', 'ringplanet', 2, 0, 1, 1, [
 '####################',
 '#........*.........#',
 '#..................#',
 '#..................#',
 '#...#####...####...#',
 '#.....*.......*....#',
 '#..................#',
 '#..................#',
 '....................',
 '.........^^^........',
 '####################',
 '####################']),
room('nebula', 'The Nebula', 'nebula', 0, 0, 2, 1, [
 '########################################',
 '#...........!!!...*....................#',
 '#......................................#',
 '#................................*.....#',
 '#...............................####...#',
 '#......................................#',
 '#......................................#',
 '#......................................#',
 '#.......................................',
 '#.*.^^^^^^^^^^^^^^^^^^^^^...........k...',
 '###########################G...G########',
 '###########################G...G########']),
]

FLIP_MOVEY = """function moveY(s, dy) {
  const p = s.p;
  if (s.world.noAir && s.layer === 1) { moveYUp(s, dy); return; }
"""
MOVE_UP = """/* moon boots: with gravity flipped you fall up and stand on ceilings; ledges and pencil lines do not hold you */
function moveYUp(s, dy) {
  const p = s.p;
  const tx0 = Math.floor(p.x / T), tx1 = Math.floor((p.x + p.w - 0.001) / T);
  let ny = p.y + dy, landed = false, gk = '';
  if (dy < 0) {
    const ty = Math.floor(ny / T);
    for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { ny = (ty + 1) * T; landed = true; gk = 'tile'; p.vy = 0; break; }
  } else if (dy > 0) {
    const ty = Math.floor((ny + p.h - 0.001) / T);
    for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { ny = ty * T - p.h; p.vy = 0; p.jumpHeld = false; ev(s, 'bonk'); break; }
  } else {
    const t = p.y, ty = Math.floor((t - 0.5) / T);
    if (Math.abs(t - (ty + 1) * T) < 0.02) for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { landed = true; gk = 'tile'; }
  }
  p.y = ny; p.onGround = landed; p.gk = gk;
}

/* snorkel: is the middle of the doodle in water? */"""

if __name__ == '__main__':
    core = 'src/core.js'
    put_rooms(core, 12, 'World 12: Outer Space, the finale.  The moon boots (8): press Flip while standing to flip gravity and walk on\n   ceilings.  No air in space: no gliding, no balloon.  ! = spikes hanging down from a ceiling.', R)
    if '--rooms-only' in sys.argv: print('rooms written'); sys.exit()
    patch(core, [
    ("RAIN: 14, WATER: 15, SHADOW: 16 };", "RAIN: 14, WATER: 15, SHADOW: 16, SPIKEDN: 17 };"),
    ("'~': 15, '%': 16 };", "'~': 15, '%': 16, '!': 17 };"),
    ("'7': 'balloon' };", "'7': 'balloon', '8': 'boots' };"),
    ("function buildWorld(rooms) {", "function buildWorld(rooms, opts) {"),
    ("  return { W, H, GW, GH, tiles, cellRoom, rooms, ents, byRoom, bolts, doors, start, scrapN, bookN };",
     "  return { W, H, GW, GH, tiles, cellRoom, rooms, ents, byRoom, bolts, doors, start, scrapN, bookN, noAir: !!(opts && opts.noAir) };"),
    ("function moveY(s, dy) {\n  const p = s.p;\n", FLIP_MOVEY),
    ("/* snorkel: is the middle of the doodle in water? */", MOVE_UP),
    ("function onOneWay(s) {\n  const p = s.p;\n  if (!p.onGround) return false;\n",
     "function onOneWay(s) {\n  const p = s.p;\n  if (!p.onGround || (s.world.noAir && s.layer === 1)) return false;\n"),
    ("function spikeBox(tx, ty) { return { x: tx * T + 2, y: ty * T + 9, w: 12, h: 7 }; }\n",
     "function spikeBox(tx, ty) { return { x: tx * T + 2, y: ty * T + 9, w: 12, h: 7 }; }\nfunction spikeBoxDn(tx, ty) { return { x: tx * T + 2, y: ty * T, w: 12, h: 7 }; } // spikes hanging from a ceiling\n"),
    ("if (tileAt(s, tx, ty) === TL.SPIKE && hit(pr, spikeBox(tx, ty))) { spiked = true; break; }",
     "{ const c = tileAt(s, tx, ty); if ((c === TL.SPIKE && hit(pr, spikeBox(tx, ty))) || (c === TL.SPIKEDN && hit(pr, spikeBoxDn(tx, ty)))) { spiked = true; break; } }"),
    ("if (spiked || p.y > w.H * T + 8) { hazard(s); return; }", "if (spiked || p.y > w.H * T + 8 || p.y < -24) { hazard(s); return; }"),
    # gravity frame
    ("  s.time++;\n", "  s.time++;\n  const g = w.noAir && s.layer === 1 ? -1 : 1; p.gf = g; // moon boots: gravity points up while flipped\n"),
    ("  // sticky tape: jump off a wall. Holding toward the wall hops up it; anything else leaps away.\n  let drew = false;\n",
     "  p.vy *= g; // vertical physics runs in the doodle's own frame (in space, gravity can point up)\n  // sticky tape: jump off a wall. Holding toward the wall hops up it; anything else leaps away.\n  let drew = false;\n"),
    ("  moveX(s, p.vx);\n", "  p.vy *= g;\n  moveX(s, p.vx);\n"),
    ("const canDraw = s.powers.pencil && p.pencil && !p.onGround", "const canDraw = s.powers.pencil && p.pencil && g > 0 && !p.onGround"),
    ("  p.float = !!s.powers.balloon && inp.jump", "  p.float = !!s.powers.balloon && !w.noAir && inp.jump"),
    ("  p.glide = s.powers.plane && inp.jump && !p.float", "  p.glide = s.powers.plane && !w.noAir && inp.jump && !p.float"),
    ("if (wasGround && p.vy >= 0) p.bounceOK = false;", "if (wasGround && p.vy * g >= 0) p.bounceOK = false;"),
    ("    } else if (dir && p.vy > -1 && wallAt(s, dir)) {", "    } else if (dir && p.vy * g > -1 && wallAt(s, dir)) {"),
    ("      if (p.vy > PH.CLING_SLIDE) p.vy = PH.CLING_SLIDE;\n", "      if (p.vy * g > PH.CLING_SLIDE) p.vy = PH.CLING_SLIDE * g;\n"),
    ("  // page flip\n  if (inp.flip && s.powers.flip) tryFlip(s);\n",
     "  // page flip; in space the moon boots flip gravity instead (only while standing)\n"
     "  if (inp.flip && s.powers.flip) {\n"
     "    if (!w.noAir) tryFlip(s);\n"
     "    else if (s.powers.boots && (p.onGround || p.coyote > 0) && !p.hangB && !p.zipB) { s.layer = 1 - s.layer; p.onGround = false; p.coyote = 0; p.vy = 0; p.wallDir = 0; p.jumpBuf = 0; ev(s, 'gflip', s.layer); }\n"
     "    else ev(s, 'gflipNo');\n"
     "  }\n"),
    # safe spots remember which way gravity pointed
    ("  if (!(p.onGround && p.gk === 'tile' && p.dashT === 0 && p.kb === 0)) return;\n  const by = Math.floor((p.y + p.h + 1) / T);\n",
     "  if (!(p.onGround && p.gk === 'tile' && p.dashT === 0 && p.kb === 0)) return;\n  const up = s.world.noAir && s.layer === 1, by = up ? Math.floor((p.y - 1) / T) : Math.floor((p.y + p.h + 1) / T);\n"),
    ("  if (ok(l) && ok(r) && !overlapsCode(s, p.x - 4, p.y, p.w + 8, p.h, TL.SPIKE)) { p.safeX = p.x; p.safeY = p.y; }",
     "  if (ok(l) && ok(r) && !overlapsCode(s, p.x - 4, p.y, p.w + 8, p.h, TL.SPIKE) && !overlapsCode(s, p.x - 4, p.y, p.w + 8, p.h, TL.SPIKEDN)) { p.safeX = p.x; p.safeY = p.y; p.safeL = s.layer; }"),
    ("    if (--s.freeze === 0) { p.x = p.safeX; p.y = p.safeY;", "    if (--s.freeze === 0) { if (w.noAir) s.layer = p.safeL || 0; p.x = p.safeX; p.y = p.safeY;"),
    ("  // never respawn inside a layer block\n", "  if (w.noAir) { s.layer = 0; p.safeL = 0; } // respawn the right way up\n  // never respawn inside a layer block\n"),
    ("  { id: 'party', name: 'Birthday Party', rooms: ROOMS11 },\n];", "  { id: 'party', name: 'Birthday Party', rooms: ROOMS11 },\n  { id: 'space', name: 'Outer Space', rooms: ROOMS12, noAir: true, wip: true },\n];"),
    ])
    patch('src/game.js', [("const BUILT = WL.map((w) => buildWorld(w.rooms));", "const BUILT = WL.map((w) => buildWorld(w.rooms, w));")])
    patch('test/info.js', [("w = C.buildWorld(W.rooms)", "w = C.buildWorld(W.rooms, W)")])
    patch('test/reach.js', [
    ("const world = C.buildWorld(C.WORLDS[WIDX - 1].rooms);", "const world = C.buildWorld(C.WORLDS[WIDX - 1].rooms, C.WORLDS[WIDX - 1]);"),
    ("        const c = C.tileAt(s, tx, ty), g = C.tileAt(s, tx, ty + 1);\n        ok = !C.solidCode(s, c) && c !== C.TL.SPIKE && (C.solidCode(s, g) || g === C.TL.ONEWAY);\n",
     "        const c = C.tileAt(s, tx, ty);\n"
     "        if (world.noAir && layer === 1) { const g = ty > 0 ? C.tileAt(s, tx, ty - 1) : 1; ok = !C.solidCode(s, c) && c !== C.TL.SPIKE && c !== C.TL.SPIKEDN && C.solidCode(s, g); } // standing on a ceiling\n"
     "        else { const g = C.tileAt(s, tx, ty + 1); ok = !C.solidCode(s, c) && c !== C.TL.SPIKE && c !== C.TL.SPIKEDN && (C.solidCode(s, g) || g === C.TL.ONEWAY); }\n"),
    ("  const y = (seg.ty + 1) * T - 14, out = [];", "  const y = world.noAir && seg.layer === 1 ? seg.ty * T : (seg.ty + 1) * T - 14, out = [];"),
    ("    if (C.overlapsCode(s, x, y, 12, 14, C.TL.SPIKE)) continue;", "    if (C.overlapsCode(s, x, y, 12, 14, C.TL.SPIKE) || C.overlapsCode(s, x, y, 12, 14, C.TL.SPIKEDN)) continue;"),
    ("  const layers = P.flip ? [0, 1] : [0];", "  const layers = world.noAir ? (P.boots ? [0, 1] : [0]) : (P.flip ? [0, 1] : [0]);"),
    ("    const ty = Math.round((y + 14) / T) - 1, m = SM[layer][color || 0];", "    const ty = world.noAir && layer === 1 ? Math.round(y / T) : Math.round((y + 14) / T) - 1, m = SM[layer][color || 0];"),
    ("      if (sc.hold) inp.jump = 1;\n", "      if (sc.hold) inp.jump = 1;\n      if (sc.flipAt !== undefined && f === sc.flipAt) inp.flip = 1;\n"),
    ("  if (P.balloon) {", "  if (P.boots) {\n    // walk, flip gravity while still standing, then steer as you fall up (or down)\n    for (const dir of [-1, 0, 1]) for (const pre of [0, 6, 14, 24]) for (const adir of [-1, 0, 1]) { if (dir === 0 && pre > 0) continue; out.push({ dir, pre, jump: 0, flipAt: pre, adir, aAt: 0 }); }\n  }\n  if (P.balloon) {"),
    ("    { name: '+balloon', powers: { balloon: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n  ],\n",
     "    { name: '+balloon', powers: { balloon: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n  ],\n"
     "  12: [\n"
     "    { name: 'tools from worlds 1-11', powers: Object.assign({ tape: 1, plane: 1, brush: 1, magnet: 1, card: 1, spring: 1, umbrella: 1, snorkel: 1, flashlight: 1, mittens: 1, balloon: 1 }, W1), expect: ['s0', 's1', 's2', 's3', 'boots'] },\n"
     "    { name: '+moon boots', powers: { boots: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n"
     "  ],\n"),
    ])
    print('World 12 engine and rooms written')
