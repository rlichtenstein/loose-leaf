"""World 11: Birthday Party.  The balloon (7): hold jump in the air and it carries you straight up until its puff runs out;
landing on solid ground fills it again.  G = shiny gloss: tape will not stick, so the tall gloss chutes need the balloon."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

R = [
room('partyhall', 'The Party', 'partyhall', 1, 2, 1, 1, [
 '##############..==##',
 '#..................#',
 '#.............====.#',
 '#..................#',
 '#.............====.#',
 '#..................#',
 '#.............====.#',
 '#....*.............#',
 '...####.......====..',
 '.@.####..k..........',
 '####################',
 '####################']),
room('presents', 'Pile of Presents', 'presents', 0, 2, 1, 1, [
 '###==..#############',
 '#..................#',
 '#..====............#',
 '#..................#',
 '#..====.....*......#',
 '#..........###.....#',
 '#..====....###.....#',
 '#.........#####....#',
 '#..====...#####.....',
 '#.......#########...',
 '####################',
 '####################']),
room('cake', 'The Cake Table', 'cake', 2, 2, 1, 1, [
 '#####==..###########',
 '#..................#',
 '#....====..........#',
 '#............*.....#',
 '#....====...###....#',
 '#..........#####...#',
 '#....====..#####...#',
 '#.........#######..#',
 '.....====.#######...',
 '..........#######...',
 '####################',
 '####################']),
room('games', 'Party Games', 'games', 3, 2, 1, 1, [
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
room('balloons', 'Balloon Bunch', 'balloons', 0, 1, 1, 1, [
 '####################',
 '#..................#',
 '#.........7........#',
 '#.......####.......#',
 '#...........====...#',
 '#..................#',
 '#......====........#',
 '#..................#',
 '#...........====....',
 '#.........c.........',
 '###....#############',
 '###....#############']),
room('pinata', 'The Piñata', 'pinata', 1, 1, 1, 1, [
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
room('streamers', 'Streamers', 'streamers', 2, 1, 1, 1, [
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
room('curtains', 'The Tall Window', 'curtains', 3, 0, 1, 2, [
 '####################',
 '#..................#',
 '#...*..............#',
 '#..####............#',
 '#.........====.....#',
 '#..................#',
 '#.....====.....*...#',
 '#..............#####',
 '..........====.....#',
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
room('lights', 'String Lights', 'lights', 2, 0, 1, 1, [
 '####################',
 '#..*.......*....*..#',
 '#.####....###..###.#',
 '#..................#',
 '#.......h..........#',
 '#.............o....#',
 '#..................#',
 '#..................#',
 '....................',
 '.........^^.........',
 '####################',
 '####################']),
room('ceiling', 'Up by the Ceiling', 'ceiling', 0, 0, 2, 1, [
 '########################################',
 '#......................................#',
 '#..*...............................*...#',
 '#.####...........................#####.#',
 '#...........................h..........#',
 '#.....................*................#',
 '#..........====.....####...............#',
 '#......................................#',
 '#...======..............................',
 '#...........^^^....................k....',
 '###########################G...G########',
 '###########################G...G########']),
]

BALLOON_SCRIPTS = """  if (P.balloon) {
    // jump and keep holding: the balloon floats you up once you stop rising; let go after fh ticks, steer from aAt
    for (const dir of [-1, 0, 1]) for (const fh of [40, 70, 100, 130]) for (const adir of [-1, 0, 1]) for (const aAt of [0, 30, 60, 100, 140]) {
      if (adir === dir && aAt > 0) continue;
      out.push({ dir, pre: 0, jump: 1, jh: fh, adir, aAt });
    }
    // float, then draw a line and jump off it
    if (P.pencil) for (const dir of [-1, 0, 1]) for (const fh of [70, 130]) for (const dir2 of [-1, 0, 1]) out.push({ dir, pre: 0, jump: 1, jh: fh, adir: dir, aAt: 0, pen: fh + 4, j2: 1, dir2, jh2: 99 });
  }
  if (P.spring) {"""

if __name__ == '__main__':
    core = 'src/core.js'
    put_rooms(core, 11, 'World 11: Birthday Party.  The balloon (7): hold jump in the air to float straight up until its puff runs out;\n   it fills again when you land on solid ground.  G = shiny gloss, so the tall chutes need the balloon.', R)
    if '--rooms-only' in sys.argv: print('rooms written'); sys.exit()
    patch(core, [
    ("SWIM_SINK: 0.8, SWIM_EXIT: 4.6,\n", "SWIM_SINK: 0.8, SWIM_EXIT: 4.6,\n  // balloon: float straight up while you hold jump, for FLOAT_T ticks per landing\n  FLOAT_V: 1.8, FLOAT_ACC: 0.22, FLOAT_T: 100, FLOAT_RUN: 0.9,\n"),
    ("'6': 'mittens' };", "'6': 'mittens', '7': 'balloon' };"),
    ("kickT: 0, glide: false, color: 0,", "kickT: 0, glide: false, float: false, air: PH.FLOAT_T, color: 0,"),
    ("p.kickT = 0; p.glide = false; p.color = 0;", "p.kickT = 0; p.glide = false; p.float = false; p.air = PH.FLOAT_T; p.color = 0;"),
    ("  } else if (p.glide) {\n    const target = steer * PH.GLIDE_RUN;",
     "  } else if (p.float) {\n    const target = steer * PH.FLOAT_RUN;\n    if (p.vx < target) p.vx = Math.min(target, p.vx + PH.AIRACC); else if (p.vx > target) p.vx = Math.max(target, p.vx - PH.AIRACC);\n  } else if (p.glide) {\n    const target = steer * PH.GLIDE_RUN;"),
    ("  // paper airplane: hold jump while falling to glide\n  const wasGlide = p.glide;\n  p.glide = s.powers.plane && inp.jump && !drew",
     "  // balloon: hold jump in the air once you stop rising and it floats you straight up, until its puff runs out\n"
     "  const wasFloat = p.float;\n"
     "  p.float = !!s.powers.balloon && inp.jump && !drew && !soaked && !swim && !p.onGround && !p.wallDir && p.dashT === 0 && p.kb === 0 && p.air > 0 && (p.float || p.vy >= 0);\n"
     "  if (p.float) p.air--;\n"
     "  if (p.float && !wasFloat) ev(s, 'float');\n"
     "  if (!p.float && wasFloat && p.air <= 0) ev(s, 'deflate');\n"
     "  // paper airplane: hold jump while falling to glide\n  const wasGlide = p.glide;\n  p.glide = s.powers.plane && inp.jump && !p.float && !drew"),
    ("  else if (p.wallDir) p.vy = Math.min(p.vy + PH.G, PH.CLING_SLIDE);\n",
     "  else if (p.float) { p.vy = Math.max(p.vy - PH.FLOAT_ACC, -PH.FLOAT_V); p.jumpHeld = false; }\n  else if (p.wallDir) p.vy = Math.min(p.vy + PH.G, PH.CLING_SLIDE);\n"),
    ("    p.coyote = PH.COYOTE; p.wallDir = 0; p.glide = false; p.kickT = 0;\n", "    p.coyote = PH.COYOTE; p.wallDir = 0; p.glide = false; p.float = false; p.kickT = 0;\n"),
    ("    if (p.gk === 'tile') p.pencil = true;\n", "    if (p.gk === 'tile') { p.pencil = true; p.air = PH.FLOAT_T; }\n"),
    ("  { id: 'snow', name: 'Snow Day', rooms: ROOMS10 },\n];", "  { id: 'snow', name: 'Snow Day', rooms: ROOMS10 },\n  { id: 'party', name: 'Birthday Party', rooms: ROOMS11, wip: true },\n];"),
    ])
    patch('test/reach.js', [
    ("  if (P.spring) {", BALLOON_SCRIPTS),
    ("bounce: 0, groundT: 99, bounceOK: false, swim: false });", "bounce: 0, groundT: 99, bounceOK: false, swim: false, float: false, air: 100 });"),
    ("    { name: '+mittens', powers: { mittens: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n  ],\n",
     "    { name: '+mittens', powers: { mittens: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n  ],\n"
     "  11: [\n"
     "    { name: 'tools from worlds 1-10', powers: Object.assign({ tape: 1, plane: 1, brush: 1, magnet: 1, card: 1, spring: 1, umbrella: 1, snorkel: 1, flashlight: 1, mittens: 1 }, W1), expect: ['s0', 's1', 's2', 's3', 'balloon'] },\n"
     "    { name: '+balloon', powers: { balloon: 1 }, expect: ['s4', 's5', 's6', 's7', 's8', 's9', 's10', 's11'] },\n"
     "  ],\n"),
    ])
    print('World 11 engine and rooms written')
