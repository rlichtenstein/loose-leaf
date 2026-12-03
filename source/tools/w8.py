"""World 8: Bath Time.  ~ = water: solid ground you float on until you have the snorkel (4), then you can swim in it."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

R = [
room('bathmat', 'The Bath Mat', 'bathmat', 1, 1, 1, 1, [
 '##############==..##',
 '#..................#',
 '#.............====.#',
 '#..................#',
 '#....*........====.#',
 '#..#####...........#',
 '#.............====.#',
 '#..................#',
 '..............====..',
 '...@.......k........',
 '#########~~#########',
 '#########~~#########']),
room('basin', 'The Sink', 'basin', 0, 1, 1, 1, [
 '#####==..###########',
 '#..................#',
 '#....====..........#',
 '#..................#',
 '######........*....#',
 '#....#........#....#',
 '#.*..#~~~~~~~~#.===#',
 '###..#~~~~~~~~#....#',
 '#~~~~~~~~~~~~~#.===.',
 '#~~~~~~~~~~~~~#.....',
 '#########~~#########',
 '#########~~#########']),
room('medicine', 'Medicine Cabinet', 'medicine', 0, 0, 1, 1, [
 '####################',
 '#..................#',
 '#.............4....#',
 '#...........######.#',
 '#..................#',
 '#.................o#',
 '#....######........#',
 '#..................#',
 '#..................#',
 '#..................#',
 '#####....###########',
 '#####....###########']),
room('towels', 'Towel Rack', 'towels', 1, 0, 2, 1, [
 '########################################',
 '#......................................#',
 '#..........................*...........#',
 '#.......................=======........#',
 '#................................h.....#',
 '#...............=====..................#',
 '#......................................#',
 '#........====..........................#',
 '#.......................................',
 '#.....k.................................',
 '##############....######################',
 '##############....######################']),
room('window', 'Steamy Window', 'window', 3, 0, 1, 1, [
 '####################',
 '#..................#',
 '#....*.............#',
 '#...####...........#',
 '#..................#',
 '#........====......#',
 '#..................#',
 '#..====............#',
 '...................#',
 '...........c.......#',
 '######....##########',
 '######....##########']),
room('shower', 'The Shower', 'shower', 3, 1, 1, 1, [
 '######==..##########',
 '#.............#....#',
 '#.....====....#..*.#',
 '#.............#~####',
 '#.....====....#~####',
 '#.............#~####',
 '#..====.......#~####',
 '#.............#~####',
 '..............#~####',
 '...k...c......#~####',
 '#######~~~~~~~~~####',
 '#######~~~~~~~~~####']),
room('tub', 'The Bathtub', 'tub', 2, 1, 1, 2, [
 '####################',
 '#..................#',
 '#..................#',
 '#..................#',
 '#..................#',
 '#..................#',
 '#..................#',
 '#..................#',
 '....................',
 '....................',
 '#~~~~~~~~~~~~~~~~~~#',
 '#######~~~~~~~~~~~~#',
 '#.....#~~~~~~~~~~~~#',
 '#*....#~~~~~~~~~~~~#',
 '##...##~~~~~~~~~~~~#',
 '#~~~~~~~~~~~~~~~~~~#',
 '#~~~~~~~~~~~~#######',
 '#~~~~~~~~~~~~#.....#',
 '#~~~~~~###~~~#....*#',
 '#~~~~~~###~~~#...###',
 '~~~~~~~~~~~~~~~~~~~~',
 '~~~~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('drain', 'Down the Drain', 'drain', 1, 2, 1, 1, [
 '#########~~#########',
 '#......##~~#########',
 '#.*....##~~#########',
 '#.##...##~~#########',
 '#~~~~~~##~~#########',
 '###~~####~~#########',
 '###~~####~~#########',
 '###~~####~~#########',
 '~~~~~~~~~~~~~~~~~~~~',
 '~~~~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('pipes', 'Under the Sink', 'pipes', 0, 2, 1, 1, [
 '#########~~#########',
 '#########~~#########',
 '#.....###~~###.....#',
 '#..*..###~~###..*..#',
 '#.###.###~~###.###.#',
 '#~~~~~###~~###~~~~~#',
 '###~~####~~####~~###',
 '###~~####~~####~~###',
 '###~~~~~~~~~~~~~~~~~',
 '###~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('hamper', 'Laundry Hamper', 'hamper', 3, 2, 1, 1, [
 '####################',
 '#..................#',
 '#..............*...#',
 '#.............####.#',
 '#..................#',
 '#.........####.....#',
 '#..................#',
 '####..####.........#',
 '~~~~~~#............#',
 '~~~~~~#.....c......#',
 '####################',
 '####################']),
]

if __name__ == '__main__':
    core = 'src/core.js'
    put_rooms(core, 8, 'World 8: Bath Time.  ~ = water: you float on it like solid ground until you have the snorkel (4),\n   then you can dive in and swim.  Dry air pockets behind flooded tunnels hold most of the scraps.', R)
    if '--rooms-only' in sys.argv: print('rooms written'); sys.exit()
    patch(core, [
    ("  RAIN_V: 2.6,\n", "  RAIN_V: 2.6,\n  // snorkel: swimming\n  SWIM_RUN: 1.2, SWIM_ACC: 0.12, SWIM_UP: 0.28, SWIM_UPMAX: 2.4, SWIM_DOWN: 0.22, SWIM_DOWNMAX: 2.6, SWIM_G: 0.06, SWIM_SINK: 0.8, SWIM_EXIT: 4.6,\n"),
    ("ICE: 13, RAIN: 14 };", "ICE: 13, RAIN: 14, WATER: 15 };"),
    ("'I': 13, 'R': 14 };", "'I': 13, 'R': 14, '~': 15 };"),
    ("s: 'spring', i: 'umbrella' };", "s: 'spring', i: 'umbrella', '4': 'snorkel' };"),
    ("  return c === TL.SOLID || c === TL.GLOSS || c === TL.ICE || c === TL.SCRIBBLE ||", "  if (c === TL.WATER) return !s.powers.snorkel; // paper floats: water is solid ground until you can swim\n  return c === TL.SOLID || c === TL.GLOSS || c === TL.ICE || c === TL.SCRIBBLE ||"),
    ("  return c !== TL.GLOSS && c !== TL.ICE && solidCode(s, c);", "  return c !== TL.GLOSS && c !== TL.ICE && c !== TL.WATER && solidCode(s, c);"),
    ("  const ok = c => c === TL.SOLID || c === TL.ONEWAY || c === TL.GLOSS || c === TL.ICE;", "  const ok = c => c === TL.SOLID || c === TL.ONEWAY || c === TL.GLOSS || c === TL.ICE || (c === TL.WATER && !s.powers.snorkel);"),
    ("bounce: 0, groundT: 99, bounceOK: false, soaked: false,\n", "bounce: 0, groundT: 99, bounceOK: false, soaked: false, swim: false,\n"),
    ("p.bounce = 0; p.groundT = 99; p.bounceOK = false;", "p.bounce = 0; p.groundT = 99; p.bounceOK = false; p.swim = false;"),
    ("/* standing only on things you can drop through:", "/* snorkel: is the middle of the doodle in water? */\nfunction inWater(s) { const p = s.p; return tileAt(s, Math.floor((p.x + p.w / 2) / T), Math.floor((p.y + p.h / 2) / T)) === TL.WATER; }\n\n/* standing only on things you can drop through:"),
    ("  p.soaked = soaked;\n", """  p.soaked = soaked;
  // snorkel: swimming. Hold jump to swim up, hold down to dive; let go and you drift down slowly
  const swim = !!s.powers.snorkel && inWater(s);
  if (swim && !p.swim) ev(s, 'dive');
  if (!swim && p.swim && p.vy < 0 && inp.jump) { p.vy = -PH.SWIM_EXIT; p.jumpHeld = true; ev(s, 'surface'); } // leap out at the surface
  p.swim = swim;
"""),
    ("  else if (p.kickT > 0) p.kickT--;\n  else if (p.glide) {", "  else if (p.kickT > 0) p.kickT--;\n  else if (swim) {\n    const target = steer * PH.SWIM_RUN;\n    if (p.vx < target) p.vx = Math.min(target, p.vx + PH.SWIM_ACC); else if (p.vx > target) p.vx = Math.max(target, p.vx - PH.SWIM_ACC);\n  } else if (p.glide) {"),
    ("p.coyote === 0 && p.kb === 0 && !soaked) {\n    let side", "p.coyote === 0 && p.kb === 0 && !soaked && !swim) {\n    let side"),
    ("!p.wallDir && !drew && !soaked;", "!p.wallDir && !drew && !soaked && !swim;"),
    ("p.glide = s.powers.plane && inp.jump && !drew && !soaked &&", "p.glide = s.powers.plane && inp.jump && !drew && !soaked && !swim &&"),
    ("  else if (drew) { /* already launched this tick */ }\n", """  else if (drew) { /* already launched this tick */ }
  else if (swim) {
    if (inp.jump) p.vy = Math.max(p.vy - PH.SWIM_UP, -PH.SWIM_UPMAX);
    else if (inp.down) p.vy = Math.min(p.vy + PH.SWIM_DOWN, PH.SWIM_DOWNMAX);
    else p.vy = p.vy < PH.SWIM_SINK ? Math.min(p.vy + PH.SWIM_G, PH.SWIM_SINK) : Math.max(p.vy - 0.3, PH.SWIM_SINK);
    p.jumpBuf = 0; p.jumpHeld = false; p.coyote = 0;
  }
"""),
    ("  { id: 'backyard', name: 'Backyard at Night', rooms: ROOMS7 },\n];", "  { id: 'backyard', name: 'Backyard at Night', rooms: ROOMS7 },\n  { id: 'bath', name: 'Bath Time', rooms: ROOMS8, wip: true },\n];"),
    ])
    patch('src/game.js', [
    ("['spring'], ['umbrella']];", "['spring'], ['umbrella'], ['snorkel'], ['flashlight'], ['mittens'], ['balloon'], ['boots']];"),
    ])
    print('World 8 engine and rooms written')
