"""World 12 v2: Outer Space, reworked.

Getting the moon boots (no boots yet, only gravity strips):
  moonbase  step under the up-arrows and fall up into the Satellite
  satellite walk the ceiling; cross the crystal gap upside down (jump, then dash or draw a line above your head);
            the door hanging from the ceiling takes you to the Stars, still upside down
  stars     walk off the ceiling of the little room into the shaft and fall all the way up to the boots

Before the boots, every scrap is a different idea:
  craters   a U strip lifts you to the ceiling; walk over the crystal field and fall up into a notch (mind the alien)
  moonbase  a violet gate; the violet paint is up on the Satellite's ceiling
  satellite reach down from the ceiling (spring bounce, or jump-draw-jump) to land under a floating rock
  comet     a hall with crystals above and below: pairs of strips swap you between floor and ceiling,
            and an alien on the ceiling you have to erase

With the boots:
  capsule   catch the magnet bolt in the shaft to stop beside a nook, then flip down into it;
            an up strip caps a pit: jump down through it upside down, draw a line, flip on the line
  nebula    a hall with holes in the floor and the ceiling: flip to stay on whichever side is whole;
            orange paint: the orange bridge stops holding you, so cross on the ceiling and fall up through
            the orange ceiling into the pocket (or fall through the bridge into the asteroid belt);
            a down strip blocks flipping up: jump up through it to the ledge and flip there
  asteroids you arrive orange, so the orange rock is not there for you; flip up to the green paint,
            then flip from rock to rock to the far side
  ringplanet between a down strip and an up strip you bob forever: ride it through the rings to the scrap;
            slip out of the top to the door under the ceiling, which leads to a sealed room inside the comet

U / D = gravity strips (up / down), C = alien on a ceiling, ! = crystals hanging down.
A door with solid above and open space below hangs from the ceiling."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms

R = [
room('launchpad', 'The Launch Pad', 'launchpad', 1, 2, 1, 1, [
 '########G..G########',
 '#.......G..G.......#',
 '#.......G..G.......#',
 '#.......G..G.......#',
 '#.......G..G.......#',
 '#.......G..G.......#',
 '#..................#',
 '#..................#',
 '....................',
 '.@...k..............',
 '####################',
 '####################']),
room('craters', 'Crater Field', 'craters', 0, 2, 1, 1, [
 '####################',
 '#####*.#############',
 '#.........C....UU.D#',
 '#..............UU.D#',
 '#..............UU.D#',
 '#..............UU.D#',
 '#..............UU.D#',
 '#..............UU.D#',
 '#..............UU.D.',
 '#^^^^^^^^^^^^^^UU.D.',
 '####################',
 '####################']),
room('moonbase', 'Moon Base', 'moonbase', 2, 2, 1, 1, [
 '########GUUDDG######',
 '#.......GUUDDG.....#',
 '#.......GUUDDG.....#',
 '#####...GUUDDG.....#',
 '#...V...GUUDDG.....#',
 '#*..V...GUUDDG.....#',
 '#####===GUUDDG.....#',
 '#.......GUUDDG.....#',
 '.D...===..........D.',
 '.D.............k..D.',
 '####################',
 '####################']),
room('comet', 'Comet Tail', 'comet', 3, 2, 1, 1, [
 '####################',
 '#####r.....#########',
 '#####......#########',
 '#####......#########',
 '#####......#########',
 '#####....*.#########',
 '####################',
 '#!!D......C......D!#',
 '.D.................#',
 '.Dk.U^^^^^^^^^^^U.*#',
 '####################',
 '####################']),
room('satellite', 'The Satellite', 'satellite', 2, 1, 1, 1, [
 '####################',
 '##############!!!!##',
 '##############....##',
 '#......3.UU.......q#',
 '#........UUDD......#',
 '#.......GUUDDG.....#',
 '#.......GUUDDG.....#',
 '#..###..GUUDDG.....#',
 '#...*...GUUDDG.....#',
 '#.......GUUDDG.....#',
 '########GUUDDG######',
 '########GUUDDG######']),
room('stars', 'Among the Stars', 'stars', 3, 0, 1, 2, [
 '####################',
 '#########G8G########',
 '#########G.G########',
 '#########G.G########',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '########G...G#######',
 '#..q..........######',
 '#.............######',
 '#.............######',
 '####################',
 '####################']),
room('capsule', 'The Space Capsule', 'capsule', 1, 1, 1, 1, [
 '##..################',
 '#............#######',
 '#............#######',
 '#............#######',
 '#............#######',
 '#...#####..........#',
 '####.......GGUUUUUG#',
 '####..m....GG.....G#',
 '####....G..GG.....G#',
 '####*^^^G..GG..*..G#',
 '########G..G########',
 '########G..G########']),
room('asteroids', 'Asteroid Belt', 'asteroids', 0, 1, 1, 1, [
 '###############...##',
 '#!!!!!!!!!!!!!!...##',
 '#....OOOOOOOOOOO..##',
 '#.................2#',
 '#..................#',
 '#..................#',
 '#..................#',
 '#.*................#',
 '######.........#####',
 '#..................#',
 '#^^^^^^^^^^^^^^^^^^#',
 '####################']),
room('nebula', 'The Nebula', 'nebula', 0, 0, 2, 1, [
 '#' * 40,
 '#' * 25 + '........*.....' + '#',
 '#' * 15 + '...*' + '#' * 6 + '.' * 14 + '#',
 '#' * 16 + 'OO' + '#' * 7 + '.' * 14 + '#',
 '##!!!' + '#' * 7 + '.' * 12 + '#' + '.' * 14 + '#',
 '##...' + '#' * 7 + '.' * 12 + '#' + '.' * 14 + '#',
 '#.......C...' + '.' * 12 + '.' + '##' + 'D' * 12 + '#',
 '#*.c........' + '1' + '.' * 11 + '.' + '.' * 14 + '#',
 '######.....#' + '##' + 'OOOOOO' + '##' + '..' + '.' + '.' * 14 + '.',
 '######^^^^^#' + '##' + '.' * 8 + '..' + '.' + '.' * 9 + 'k' + '.' * 4 + '.',
 '#' * 14 + '.' * 10 + '#' * 16,
 '#' * 15 + '...' + '#' * 4 + '..' + '#' * 16]),
room('ringplanet', 'The Ringed Planet', 'ringplanet', 2, 0, 1, 1, [
 '####################',
 '#.............#...##',
 '#.....DDDDDDDD#DDD##',
 '#.............#...##',
 '#.............#...r#',
 '#.............#....#',
 '#.........#.*......#',
 '#.........#........#',
 '..........#........#',
 '.k....UUUU#UUUUUUU.#',
 '####################',
 '####################']),]

put_rooms(__file__.rsplit('/', 2)[0] + '/src/core.js', 12,
          "World 12: Outer Space, the finale (reworked).  Gravity strips (U up, D down) flip you even in midair and "
          "without boots; the moon boots (8) let you flip while standing.  No air: no gliding, no balloon.  "
          "! = crystals hanging from a ceiling, C = an alien that walks on ceilings", R)
print('ok')
