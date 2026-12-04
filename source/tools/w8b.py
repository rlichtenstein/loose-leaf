"""World 8 v2: Bath Time, reworked around bath taps.

T = tap (touch it to turn it).  In each room, Y = water while the taps are on, Z = water while they are off.
Until you have the snorkel, water holds you up like a floor (and rising water lifts you); after, you swim in it.
A scrap, tap, door or enemy drawn in the middle of water is under water.

Before the snorkel:
  bathmat   touching the tap drains the little tub: drop in for the scrap, then touch the tap at the bottom
            and the water floats you back out
  basin     the drainpipe and the sink bowl share their taps: fill the pipe and the water carries you up
            to the medicine cabinet (where the snorkel is), and that also empties the bowl with a scrap in it
  towels    two long basins under the towel rack, one tap between them: crossing the first one and turning
            the tap pours it into the second, which you then walk across
  window    a water plug blocks the hall; go round over the top and drop in beside the tap, which opens
            the plug for your way back
With the snorkel:
  medicine  swim through the flooded drawer to the dry back corner
  shower    swim up the shower stream to a nook only it reaches
  tub       swim down to the tap at the bottom of the bath: it pours the bath into the tall side tank,
            which you then swim up; and a flooded passage under the bath with ducks in it
  drain     erase a scribble cage under water; a door under water opens into a sealed nook in the towel rack
  pipes     leap out of the water and swing across on the magnet bolts
  hamper    a flooded hamper with page walls: flip the page under water to get through"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms, patch

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

R = [
room('bathmat', 'The Bath Mat', 'bathmat', 1, 1, 1, 1, [
 '##==################',
 '#..................#',
 '#===...............#',
 '#..................#',
 '#===...............#',
 '#..................#',
 '#===...............#',
 '#..................#',
 '.===.GZZZZZZG.......',
 '.@.T.G*ZZZZTG...k...',
 '#########~~#########',
 '#########~~#########']),
room('basin', 'The Sink', 'basin', 0, 1, 1, 1, [
 '#GYYG#..############',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYYG' + '.' * 14 + '#',
 '#GYY....GZZZZZZG....',
 '#GTY..k.GZZZZ*ZG.T..',
 '#########~~#########',
 '#########~~#########']),
room('medicine', 'Medicine Cabinet', 'medicine', 0, 0, 1, 1, [
 '####################',
 '#..................#',
 '#.4................#',
 '######.............#',
 '#..................#',
 '#.....===..........#',
 '#........###########',
 '#.....===~~~~~~~.*.#',
 '#........~~~~~~~~~##',
 '#...===..###########',
 '#........###########',
 '#G..GG..G###########']),
room('towels', 'Towel Rack', 'towels', 1, 0, 2, 1, [
 '#' * 40,
 '#....' + '#' * 28 + '......#',
 '#....' + '#' * 17 + '.....' + '#' * 6 + '......#',
 '#....' + '#' * 17 + '.q.*.' + '#' * 6 + '......#',
 '#....' + '#' * 28 + '......#',
 '#....' + '#' * 28 + '......#',
 '#....' + '#' * 28 + '......#',
 '#....' + '#' * 28 + '......#',
 '#....' + '#' * 28 + '.......',
 '#....' + '.' * 13 + 'T.' + '.' * 13 + '..*.k..',
 '##..#' + 'Z' * 13 + '##' + 'Y' * 13 + '#' * 7,
 '##..#' + '^' * 13 + '##' + '^' * 13 + '#' * 7]),
room('window', 'Steamy Window', 'window', 3, 0, 1, 1, [
 '####################',
 '#..........#########',
 '#..........#########',
 '#..........#########',
 '#....==##..#########',
 '#......#G..G########',
 '#..==..#G..G########',
 '#......#G..G########',
 '.==...ZZ....Y......#',
 '......ZZT...Y....*T#',
 '#' * 14 + '..' + '####',
 '#' * 14 + '..' + '####']),
room('shower', 'The Shower', 'shower', 3, 1, 1, 1, [
 '#' * 14 + '..' + '####',
 '#' * 14 + '..' + '####',
 '......~~...#.......#',
 '......~~.*.#.......#',
 '#====.~~####.......#',
 '#.....~~...........#',
 '#.===.~~...........#',
 '#.....~~...........#',
 '#.===..............#',
 '#...............k..#',
 '####################',
 '####################']),
room('tub', 'The Bathtub', 'tub', 2, 1, 1, 2, [
 '####################',
 '#..................#',
 '#...................',
 '#...................',
 '#............#######',
 '#............#G.*.G#',
 '#.........===#GYYYG#',
 '#............#GYYYG#',
 '..........===#GYYYG#',
 '.............#GYYYG#',
 '#ZZZZZZZZZZZZ#GYYYG#',
 '#ZZZZZZZZZZZZ#GYYYG#',
 '#ZZZZZZZZZZZZ#GYYYG#',
 '#ZZZZZZZZZZZZ#GYYYG#',
 '#ZZZZZZZZZZZZ#GYYYG#',
 '#ZZZZZZZZZZZZZZYYYG#',
 '#ZZZZZZZZZZZZZZYYYG#',
 '#ZTZZZZZZZZZZZZYYYG#',
 '#####~~#############',
 '#~~~~~#~~~~~~#~~*~~#',
 '~~~~~~#~~o~~~#~~~~~~',
 '~~~~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('drain', 'Down the Drain', 'drain', 1, 2, 1, 1, [
 '#########~~#########',
 '#########~~#########',
 '#~~~~~~~~~~~~~~~~~~#',
 '#~~SSS~~~~~~~~~~~~~#',
 '#~~S*S~~~~~####~~~~#',
 '#~~SSS~~~~~~~~#~~~~#',
 '#~~~~~~~~~~~~~#~~o~#',
 '#~~~~~~~~####~#~~~~#',
 '~~~~~~~~~~~~~~#~~~~~',
 '~~q~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('pipes', 'Under the Sink', 'pipes', 0, 2, 1, 1, [
 '#########~~#########',
 '#########~~#########',
 '#........~~.....*..#',
 '#..m.....~~..m.###.#',
 '#........~~........#',
 '#........~~........#',
 '#........~~........#',
 '#~~~~~~~~~~~~~~~~~~#',
 '#~~~~~~~~~~~~~~~~~~~',
 '#~~~~~~~~~~~~~~~~~~~',
 '####################',
 '####################']),
room('hamper', 'Laundry Hamper', 'hamper', 3, 2, 1, 1, [
 '####################',
 '#~~~A~~~B~~~A~~~~~~#',
 '#~~~A~~~B~~~A~~~~~~#',
 '#~~~A~~~B~~~A~~~~~~#',
 '#~~~A~~~B~~~A~~~~~~#',
 '#~~~A~~~B~~~A~~~~*~#',
 '#~~~A~~~B~~~A~~~~~~#',
 '#~~~A~~~B~~~A~~~~~~#',
 '~~~~A~~~B~~~A~~~~~~#',
 '~~~~A~~~B~~~A~~o~~~#',
 '####################',
 '####################']),
]

put_rooms(CORE, 8,
          "World 8: Bath Time (reworked).  ~ = water: you float on it like solid ground until you have the snorkel (4), "
          "then you can dive in and swim.  T = tap: touch it to turn it; Y = water while a room's taps are on, Z = water "
          "while they are off", R)
if 'rooms: ROOMS8, rev: 2, fillEnts: true' not in open(CORE).read():
    patch(CORE, [("  { id: 'bath', name: 'Bath Time', rooms: ROOMS8, rev: 2 },", "  { id: 'bath', name: 'Bath Time', rooms: ROOMS8, rev: 2, fillEnts: true },")])
print('ok')
