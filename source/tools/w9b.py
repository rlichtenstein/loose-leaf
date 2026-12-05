"""World 9 v2: The Attic, reworked around lamps and a flashlight beam.

% = shadow, solid wherever no light falls on it.  L = lamp, J = night light.  Every lamp in the attic is on one
circuit: touching any lamp pulls its cord, so all the L lamps light up and all the J lamps go dark (or back).
A lit lamp melts the shadow within 3 tiles of it.  The flashlight (5) melts the shadow you touch, a few tiles
ahead of you, and straight down while you hold down; it cannot point up.

Before the flashlight:
  hatch     pull the lamp's cord and its light melts one side of the cage around a scrap
  boxes     stand on the shadowy lid of a box and pull the cord beside you: the lid melts and you drop in
  trunk     an airlock: the outer door melts when the lights are on, the inner door when they are off,
            and the only cord between them is inside
  chimney   (on the way to the flashlight) a cord at the bottom lights the lamp over the soot plug
With the flashlight:
  chimney   face the shadow beside the flashlight; shine down through floor after floor of the side shaft
  rafters   glide through a row of shadow pillars over a floor of nails (your light melts them as you go)
  roundwin  jump at a shadowy alcove across a gap: your light melts its wall before you hit it
  wardrobe  face the shadow to clear the way to a magnet bolt, then swing across
  cobwebs   a shadow floor over nails: find the one safe place to shine down through
  horse     shine down into a chamber of nails and stop your fall (pencil, or glide) above the one ledge
  oldlamp   the door is a night-light wall and the way up is a lamp-lit ceiling, so you can never have both,
            until you walk through the door with your own light"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

R = [
room('hatch', 'The Attic Hatch', 'hatch', 1, 1, 1, 1, [
 '############..==####',
 '#..................#',
 '#...........====...#',
 '#..................#',
 '#.%%%.......====...#',
 '#.%*%.L............#',
 '########....====...#',
 '#..................#',
 '.===........====....',
 '....@......k........',
 '#===################',
 '#...################']),
room('boxes', 'Cardboard Boxes', 'boxes', 0, 1, 1, 1, [
 '#==#################',
 '#...............%%%#',
 '#====...........%%%#',
 '#...............%q%#',
 '#====......L...#####',
 '#........#%%%%#....#',
 '#====....#....#....#',
 '#........#....#....#',
 '#====....#....#.....',
 '#........#.*.L#.....',
 '###======###########',
 '###......###########']),
room('rafters', 'The Rafters', 'rafters', 0, 0, 2, 1, [
 '#' * 40,
 '#' + '..' + '...' + '..%..%..%.' + '.....' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '..' + '###' + '..%..%..%.' + '.....' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '..' + '...' + '..%..%..%.' + '.....' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '==' + '...' + '..%..%..%.' + '.....' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '..' + '...' + '..%..%..%.' + '.....' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '==' + '...' + '^' * 10 + '...*.' + '%' + '.' * 9 + '.' * 8 + '#',
 '#' + '..' + '#' * 28 + '.' * 8 + '#',
 '#' + '==' + '.' * 30 + '===' + '....',
 '#' + '..' + '.' * 17 + 'k' + '.' * 19,
 '#' + '..' + '#' * 29 + '....' + '###' + '#',
 '#' + '..' + '#' * 29 + '....' + '###' + '#']),
room('trunk', 'The Old Trunk', 'trunk', 2, 1, 1, 1, [
 '###########..#######',
 '#..............#...#',
 '#..............#q.*#',
 '#........###########',
 '#........#..L...####',
 '#........#......####',
 '#........#......#..#',
 '#........#.====.#..#',
 '.......L.%......%.J.',
 '.k.......%..*...%...',
 '####################',
 '####################']),
room('roundwin', 'The Round Window', 'roundwin', 2, 0, 1, 1, [
 '####################',
 '#..................#',
 '#..............#####',
 '#..............%...#',
 '#..............%...#',
 '#..............%.*.#',
 '#.#####........#####',
 '#..................#',
 '..===..............#',
 '.......^^^^..^^....#',
 '###########..#######',
 '###########..#######']),
room('chimney', 'The Chimney', 'chimney', 3, 0, 1, 2, [
 '####################',
 '#............#######',
 '#.5..........%%....#',
 '#####........%%..*.#',
 '#.......====########',
 '#............#######',
 '#....====....#######',
 '#............#######',
 '#........====#######',
 '#..L.........#######',
 '#....====....#######',
 '##%%%###############',
 '#.====...........###',
 '#............#...###',
 '#.......====.#%%%###',
 '#............#...###',
 '#..====......#...###',
 '#............#%%%###',
 '#.......====.#...###',
 '#L...........#...###',
 '....====.....%...###',
 '.........k...%.*.###',
 '####G===G###########',
 '####G...G###########']),
room('wardrobe', 'The Wardrobe', 'wardrobe', 1, 2, 1, 1, [
 '#...################',
 '#....%.........#####',
 '#....%.........#####',
 '#....%.........#####',
 '#....%.........#####',
 '#....%..m...*..#####',
 '#==##%^^^^^###.#####',
 '#..#################',
 '.==.................',
 '....k...............',
 '####################',
 '####################']),
room('cobwebs', 'Cobweb Corner', 'cobwebs', 0, 2, 1, 1, [
 '###......###########',
 '#..................#',
 '#..................#',
 '#..................#',
 '#..%%%%%%%%%%%%#####',
 '#.#............#...#',
 '#.#^^^^^^*.^^^^#...#',
 '#.#######%%#####...#',
 '#...................',
 '#...................',
 '####################',
 '####################']),
room('horse', 'Rocking Horse', 'horse', 2, 2, 1, 1, [
 '####################',
 '#..................#',
 '#..................#',
 '#===####%%%G########',
 '#===###G......######',
 '#...###G.....*######',
 '#===###G^^^^%%######',
 '#...########..######',
 '.===................',
 '....................',
 '####################',
 '####################']),
room('oldlamp', 'The Old Lamp', 'oldlamp', 3, 2, 1, 1, [
 '####G...G###########',
 '#..................#',
 '#..................#',
 '#..................#',
 '#.........######===#',
 '#.........#.L.#....#',
 '#.........#.*.#.===#',
 '#.........#%%%#....#',
 '.......J.%.....#===#',
 '...k.....%.....#...#',
 '####################',
 '####################']),
]

put_rooms(CORE, 9,
          "World 9: The Attic (reworked).  % = shadow: solid wherever no light falls on it.  L = lamp, J = night "
          "light; every lamp is on one circuit, so pulling any cord swaps which ones are lit.  The flashlight (5) "
          "melts shadow where you point it: ahead of you, what you touch, and down while you hold down", R)
patch(CORE, [("  LAMP_R: 4.5,", "  LAMP_R: 3,")]) if 'LAMP_R: 4.5,' in open(CORE).read() else None
print('ok')
