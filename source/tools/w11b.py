"""World 11 v2: Birthday Party, reworked.

Getting the balloon: green paint (top of the present pile) -> through the green gate in the Cake room to door q
-> a hidden nook beside the Balloon room with violet paint -> through the violet gate -> the balloon.

With the balloon, every scrap is a different idea:
  ceiling   float straight up the chute into a scrap, then learn that pins pop the balloon;
            glide over the candles into the updraft, which lifts you to a scrap no float can reach
  lights    ride the party fan along the ceiling into an alcove; relay over candles using helium tanks
  curtains  a shaft too tall for one float: catch the helium tank on the way up; float to the orange pot,
            then bring orange paint back down to the gated nook; float beside a scribbled-up alcove and erase it
  cake      a sealed nook you can see early on, reached through a door up by the ceiling
H = helium tank, > < = fans, ! = hanging pins, W = updraft."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

R = [
room('partyhall', 'The Party', 'partyhall', 1, 2, 1, 1, [
 '##############..==##',
 '#..................#',
 '#.............====.#',
 '#.SSS..............#',
 '#.S*S.........====.#',
 '#.SSS..............#',
 '#.#####.......====.#',
 '#..................#',
 '.......##.....====..',
 '.@.....##..k........',
 '####################',
 '####################']),
room('presents', 'Pile of Presents', 'presents', 0, 2, 1, 1, [
 '##############G...G#',
 '#.............G...G#',
 '#.............G...G#',
 '#........2....G...G#',
 '#........##...G...G#',
 '#........##........#',
 '#.......####.......#',
 '####....####.......#',
 '#..P...######.......',
 '#*.P...######.......',
 '####################',
 '####################']),
room('cake', 'The Cake Table', 'cake', 2, 2, 1, 1, [
 '#####==..###########',
 '#...G.........N....#',
 '#r.*G====.....N....#',
 '#####.........N....#',
 '#....====.....N....#',
 '#.............N....#',
 '#....====..##.N....#',
 '#.........####N..q.#',
 '.....====.####N#####',
 '.........#####N.*..#',
 '####################',
 '####################']),
room('games', 'Party Games', 'games', 3, 2, 1, 1, [
 '########====########',
 '#..................#',
 '#.......====.......#',
 '#............m...m.#',
 '#.......====.......#',
 '#..................#',
 '#.......====......*#',
 '#.................##',
 '#.......====.......#',
 '#...c.......^^^^^^^#',
 '####################',
 '####################']),
room('balloons', 'Balloon Bunch', 'balloons', 0, 1, 1, 1, [
 '###G...G############',
 '###G...G############',
 '###G...G############',
 '###G...G############',
 '#..G...G...........#',
 '#..G...G...........#',
 '#..................#',
 '#..........7.......#',
 '#.........###.......',
 '#..c....k...........',
 '###############...##',
 '###############...##']),
room('pinata', 'The Piñata', 'pinata', 1, 1, 1, 1, [
 '#######G...G########',
 '#######G...G########',
 '#######G...G########',
 '#######G...G########',
 '#......G...G.......#',
 '######.G...G.......#',
 '#V...#.G...G.......#',
 '#V...#.G...G.......#',
 '.V...#..............',
 '.Vq3.#....c.k.......',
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
 '#..............G.*.G',
 '#..1...........G...G',
 '#.GGG......GGGGG...G',
 '#..........S...G...G',
 '#..........S.*.G...G',
 '#..........GGGGG...G',
 '#..............G...G',
 '#..............G...G',
 '#..k...........G.H.G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '##########G...GG...G',
 '#....O.............G',
 '#.*..O.............G',
 '.#######...........G',
 '..............k....G',
 '########....#######G',
 '########....#######G']),
room('lights', 'String Lights', 'lights', 2, 0, 1, 1, [
 '####################',
 '#>>>>>>>>>>>*>>>...#',
 '#>>>>>>>>>>>>>>>...#',
 '#>>>>>>>>>>>>>>>..u#',
 '#...^^^^^^^^^^^^GGG#',
 '#...GGGGGGGGGGGGGGG#',
 '#................*.#',
 '#.......H....H....##',
 '...................#',
 '..k.^^^^^^^^^^^^^^^#',
 '####################',
 '####################']),
room('ceiling', 'Up by the Ceiling', 'ceiling', 0, 0, 2, 1, [
 '########################################',
 '#!!!!!!!!!!!!!!!!!!!!!!!!..............#',
 '#...............*......................#',
 '#...............WW.....................#',
 '#....*..........WW.....................#',
 '#...............WW.....................#',
 '#...............WW.....................#',
 '#...............WW...............u..r..#',
 '#...............WW..............######..',
 '#........^^^^^^^^^^^^^^^^...........k...',
 '###G...G###################G...G########',
 '###G...G###################G...G########']),
]

BALLOON_SCRIPTS_OLD = """    if (P.pencil) for (const dir of [-1, 0, 1]) for (const fh of [70, 130]) for (const dir2 of [-1, 0, 1]) out.push({ dir, pre: 0, jump: 1, jh: fh, adir: dir, aAt: 0, pen: fh + 4, j2: 1, dir2, jh2: 99 });
  }"""
BALLOON_SCRIPTS_NEW = """    if (P.pencil) for (const dir of [-1, 0, 1]) for (const fh of [70, 130]) for (const dir2 of [-1, 0, 1]) out.push({ dir, pre: 0, jump: 1, jh: fh, adir: dir, aAt: 0, pen: fh + 4, j2: 1, dir2, jh2: 99 });
    // keep holding past the puff to glide on (helium tanks restart the float), steering once or twice on the way
    for (const dir of [-1, 0, 1]) for (const fh of [160, 240]) for (const adir of [-1, 1]) for (const aAt of [10, 40, 80]) for (const adir2 of [-adir, 0]) for (const aAt2 of [aAt + 40, aAt + 90]) out.push({ dir, pre: 0, jump: 1, jh: fh, adir, aAt, adir2, aAt2 });
  }"""

if __name__ == '__main__':
    core = 'src/core.js'
    put_rooms(core, 11, 'World 11: Birthday Party (reworked).  The balloon (7): hold jump in the air to float straight up until its puff\n   runs out; it fills again when you land on solid ground, or at a helium tank (H) in midair.  > < = party fans that\n   blow you sideways in the air, ! = pins that pop a floating balloon, W = updraft for gliding.', R)
    if '--rooms-only' in sys.argv: print('rooms written'); sys.exit()
    patch(core, [("  { id: 'party', name: 'Birthday Party', rooms: ROOMS11 },", "  { id: 'party', name: 'Birthday Party', rooms: ROOMS11, rev: 2 },")])
    patch('test/reach.js', [
      ("byRoom: world.byRoom.map(list => list.filter(e => e.k === 'pot'))", "byRoom: world.byRoom.map(list => list.filter(e => e.k === 'pot' || e.k === 'tank'))"),
      (BALLOON_SCRIPTS_OLD, BALLOON_SCRIPTS_NEW),
      ("        if (rel >= sc.aAt) d = sc.adir;\n", "        if (rel >= sc.aAt) d = sc.adir;\n        if (sc.adir2 !== undefined && rel >= sc.aAt2) d = sc.adir2;\n"),
    ])
    print('World 11 v2 written')
