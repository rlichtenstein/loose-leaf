"""World 12 v2 engine: gravity strips, upside-down pencil lines, ceiling aliens and ceiling doors.

U = gravity strip pointing up: the moment your middle is in one, gravity points up (even in midair, even without boots).
D = gravity strip pointing down.  Both keep their effect after you leave them.
C = an alien that walks along a ceiling.
A story door placed right under a ceiling (solid above, open below) hangs upside down: you reach it walking on
the ceiling, and you come out of it standing on the ceiling.  Your gravity goes through doors with you.
Pencil lines now work upside down: drawn above your head, they hold you from falling up."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

patch(CORE, [
 ("SPIKEDN: 17, FANL: 18, FANR: 19 };", "SPIKEDN: 17, FANL: 18, FANR: 19, GUP: 20, GDN: 21 };"),
 ("'!': 17, '<': 18, '>': 19 };", "'!': 17, '<': 18, '>': 19, 'U': 20, 'D': 21 };"),
 # ceiling aliens
 ("        else if (c === 'c') ents.push({ k: 'enemy', type: 'crawl', x: px + 2, y: py + 8, w: 12, h: 8, room: ri });\n",
  "        else if (c === 'c') ents.push({ k: 'enemy', type: 'crawl', x: px + 2, y: py + 8, w: 12, h: 8, room: ri });\n"
  "        else if (c === 'C') ents.push({ k: 'enemy', type: 'crawlC', x: px + 2, y: py, w: 12, h: 8, room: ri });\n"),
 # ceiling doors (space only)
 ("  for (const d of doors) d.to = doors.find(o => o !== d && o.ch === d.ch) || null;\n",
  "  for (const d of doors) d.to = doors.find(o => o !== d && o.ch === d.ch) || null;\n"
  "  if (opts && opts.noAir) for (const d of doors) {\n"
  "    // a door hanging under a ceiling (solid above, open below) is upside down\n"
  "    const tx = Math.floor((d.x + 6) / T), ty = Math.floor((d.y + 14) / T), at = (x, y) => tiles[y * W + x];\n"
  "    if (ty > 0 && ty + 1 < H && at(tx, ty - 1) === TL.SOLID && at(tx, ty + 1) !== TL.SOLID) { d.up = true; d.y = ty * T; }\n"
  "  }\n"),
 ("  p.x = t.x + t.w / 2 - p.w / 2; p.y = t.y + t.h - p.h;\n",
  "  p.x = t.x + t.w / 2 - p.w / 2; p.y = t.up ? t.y : t.y + t.h - p.h; // upside-down doors let you out against the ceiling\n"),
 # enemies
 ("    } else if (e.type === 'bobV') {\n",
  "    } else if (e.type === 'crawlC') {\n"
  "      // walks along the underside of a ceiling, turning at walls and at the end of the ceiling\n"
  "      const front = e.vx > 0 ? e.x + e.w + e.vx : e.x + e.vx;\n"
  "      const col = Math.floor(front / T), row = Math.floor(e.y / T);\n"
  "      const wall = solidCode(s, tileAt(s, col, row)), ceil = solidCode(s, tileAt(s, col, row - 1));\n"
  "      if (wall || !ceil) e.vx = -e.vx; else e.x += e.vx;\n"
  "    } else if (e.type === 'bobV') {\n"),
 # pencil lines: normal ones are ignored while falling up, upside-down ones while falling down
 ("    for (const pl of s.plats) {\n      if (p.x < pl.x + pl.w && p.x + p.w > pl.x && oldB <= pl.y + 0.01 && newB >= pl.y && pl.y < best) { best = pl.y; gk = 'plat'; }\n",
  "    for (const pl of s.plats) {\n      if (pl.up) continue;\n      if (p.x < pl.x + pl.w && p.x + p.w > pl.x && oldB <= pl.y + 0.01 && newB >= pl.y && pl.y < best) { best = pl.y; gk = 'plat'; }\n"),
 ("    if (!landed) for (const pl of s.plats) if (p.x < pl.x + pl.w && p.x + p.w > pl.x && Math.abs(b - pl.y) < 0.02) { landed = true; gk = 'plat'; }\n",
  "    if (!landed) for (const pl of s.plats) if (!pl.up && p.x < pl.x + pl.w && p.x + p.w > pl.x && Math.abs(b - pl.y) < 0.02) { landed = true; gk = 'plat'; }\n"),
 ("/* moon boots: with gravity flipped you fall up and stand on ceilings; ledges and pencil lines do not hold you */\n"
  "function moveYUp(s, dy) {\n"
  "  const p = s.p;\n"
  "  const tx0 = Math.floor(p.x / T), tx1 = Math.floor((p.x + p.w - 0.001) / T);\n"
  "  let ny = p.y + dy, landed = false, gk = '';\n"
  "  if (dy < 0) {\n"
  "    const ty = Math.floor(ny / T);\n"
  "    for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { ny = (ty + 1) * T; landed = true; gk = 'tile'; p.vy = 0; break; }\n"
  "  } else if (dy > 0) {\n",
  "/* moon boots: with gravity flipped you fall up and stand on ceilings; ledges do not hold you, but a pencil line\n"
  "   drawn above your head does */\n"
  "function moveYUp(s, dy) {\n"
  "  const p = s.p;\n"
  "  const tx0 = Math.floor(p.x / T), tx1 = Math.floor((p.x + p.w - 0.001) / T);\n"
  "  let ny = p.y + dy, landed = false, gk = '';\n"
  "  if (dy < 0) {\n"
  "    const ty = Math.floor(ny / T);\n"
  "    let best = -Infinity;\n"
  "    for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { best = (ty + 1) * T; gk = 'tile'; break; }\n"
  "    for (const pl of s.plats) if (pl.up && p.x < pl.x + pl.w && p.x + p.w > pl.x && p.y >= pl.y - 0.01 && ny <= pl.y && pl.y > best) { best = pl.y; gk = 'plat'; }\n"
  "    if (best !== -Infinity) { ny = best; landed = true; p.vy = 0; }\n"
  "  } else if (dy > 0) {\n"),
 ("    if (Math.abs(t - (ty + 1) * T) < 0.02) for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { landed = true; gk = 'tile'; }\n  }\n",
  "    if (Math.abs(t - (ty + 1) * T) < 0.02) for (let tx = tx0; tx <= tx1; tx++) if (solidCode(s, tileAt(s, tx, ty))) { landed = true; gk = 'tile'; }\n"
  "    if (!landed) for (const pl of s.plats) if (pl.up && p.x < pl.x + pl.w && p.x + p.w > pl.x && Math.abs(t - pl.y) < 0.02) { landed = true; gk = 'plat'; }\n  }\n"),
 ("  if (!p.onGround || (s.world.noAir && s.layer === 1)) return false;\n",
  "  if (!p.onGround) return false;\n  if (s.world.noAir && s.layer === 1) return p.gk === 'plat'; // upside down, only a pencil line lets you drop (up) through it\n"),
 ("    p.y += 1; p.onGround = false; p.coyote = 0; p.jumpBuf = 0; ev(s, 'drop');\n",
  "    p.y += g; p.onGround = false; p.coyote = 0; p.jumpBuf = 0; ev(s, 'drop');\n"),
 ("  const canDraw = s.powers.pencil && p.pencil && g > 0 && !p.onGround",
  "  const canDraw = s.powers.pencil && p.pencil && !p.onGround"),
 ("    s.plats.push({ x: p.x + p.w / 2 - PH.PLAT_W / 2, y: p.y + p.h, w: PH.PLAT_W, t: PH.PLAT_T, max: PH.PLAT_T });\n",
  "    // upside down, the line goes above your head\n"
  "    s.plats.push({ x: p.x + p.w / 2 - PH.PLAT_W / 2, y: g > 0 ? p.y + p.h : p.y, w: PH.PLAT_W, t: PH.PLAT_T, max: PH.PLAT_T, up: g < 0 });\n"),
 # gravity strips
 ("  s.time++;\n  const g = w.noAir && s.layer === 1 ? -1 : 1; p.gf = g; // moon boots: gravity points up while flipped\n",
  "  s.time++;\n"
  "  // gravity strips: while your middle is in one, gravity points the way its arrows do (and stays that way after)\n"
  "  if (w.noAir) {\n"
  "    const gc = tileAt(s, Math.floor((p.x + p.w / 2) / T), Math.floor((p.y + p.h / 2) / T));\n"
  "    const want = gc === TL.GUP ? 1 : gc === TL.GDN ? 0 : s.layer;\n"
  "    if (want !== s.layer) { s.layer = want; p.onGround = false; p.coyote = 0; p.wallDir = 0; p.jumpBuf = 0; ev(s, 'gstrip', want); }\n"
  "  }\n"
  "  const g = w.noAir && s.layer === 1 ? -1 : 1; p.gf = g; // moon boots: gravity points up while flipped\n"),
 ("  { id: 'space', name: 'Outer Space', rooms: ROOMS12, noAir: true },", "  { id: 'space', name: 'Outer Space', rooms: ROOMS12, noAir: true, rev: 2 },"),
])
print('ok')
