"""World 10 rework: Snow Day.  Snow globes (Q) swap the weather for the whole world.  While it snows, pond water (X) is
ice you can walk on and icicles (K) hang solid; while the sun is out the ice is water you can swim in and the icicles
are gone.  Freezing while you are in the water lifts you up through the new ice to its top.

Scraps, one idea each:
  snowdoor  thaw the pond and dive under the ledge (the first globe)
  icepond   thaw, dive for the green pot under the ice, then freeze again and bounce up the glossy shaft through the
            green hatch: the paint stays on you when the weather changes
  sled      bounce up off the frozen pond to the ledge, thaw from up there, and the bolt in the snowball is free to zip to
  sled      (later) a sealed box you can see from the start; its door is at the top of the Ice Wall
  pines     thaw to open the icicle lid, drop down the shaft and grab the globe on the way past: the icicle floor
            freezes under you just in time
  snowman   thaw the frozen waterfall and swim up into the door inside it
  fort      mittens: the globe is frozen into the bottom of a tall icicle.  Thaw it from somewhere else, then leap out
            of the pond and grab the globe: the icicle grows back around you and carries you up into the vault
  fort      (later) the chimney out of the vault is two frozen waterfalls: thaw them from the igloo and swim in for the
            scrap inside one
  icicles   a chimney of hanging icicles to climb with the mittens
  icicles   stand on the icicle shelf, thaw, and glide through the curtain as the shelf drops away
  summit    bolt to the frozen waterfall; climb it frozen or swim up it thawed, then bolt to the summit
  igloo     the dark igloo: climb in at the top, shine down through the shadowy floors, and thaw first or the icicle
            in front of the scrap will still be there
  glacier   thaw to swim up through the ice ceiling, then freeze from above to stand on it and bounce up"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import room, put_rooms

CORE = __file__.rsplit('/', 2)[0] + '/src/core.js'

R = [
room('snowdoor', 'The Back Door', 'snowdoor', 1, 2, 1, 1, [
 '############====####',
 '#..................#',
 '#...........====...#',
 '#..................#',
 '#.......====.......#',
 '#..Q...............#',
 '#.####......====...#',
 '#..................#',
 '.......====.........',
 '.@.k..##............',
 '######X*XXXXXX######',
 '####################']),
room('icepond', 'The Frozen Pond', 'icepond', 0, 2, 1, 1, [
 '#..#################',
 '#..GGGGG...........#',
 '#..G...G...........#',
 '#..G.*.G....Q......#',
 '#..GNNNG...====....#',
 '#..G...G...........#',
 '#..G...G.......====#',
 '#..G...G...........#',
 '#..G...G...====.....',
 '#..............k....',
 '##XXX2XXXXX#########',
 '####################']),
room('sled', 'Sledding Hill', 'sled', 2, 2, 1, 1, [
 '####################',
 '#....KKK..GGG.GGGGG#',
 '#....KmK.*GGG.G...G#',
 '#Q...KKK###GG.Gu.*G#',
 'GG..........G.GGGGG#',
 '#...GGGGGGGGG.....Q#',
 '#.............=====#',
 '#..................#',
 '...........====.....',
 '............k.......',
 '#XXXXXXXX###########',
 '####################']),
room('pines', 'The Pine Trees', 'pines', 3, 2, 1, 1, [
 '####....############',
 '#..................#',
 '#..............Q...#',
 '#........####KK#####',
 '#....====...I..I####',
 '#...........IQ.I####',
 '#====.......I...*###',
 '#...........IKKI####',
 '....====....I..I####',
 '..k......c..I..I####',
 '#############^^#####',
 '####################']),
room('snowman', 'Snowman Hill', 'snowman', 1, 1, 1, 1, [
 '####################',
 '#GGGGG..XX.........#',
 '#....G..XX.........#',
 '#q..*G..XX.........#',
 '#GGGGG..XX.........#',
 '#.......Xq.........#',
 '#.......XX.........#',
 '#.......XX.........#',
 '#...................',
 '#....k........c.....',
 '############====####',
 '############....####']),
room('fort', 'The Snow Fort', 'fort', 2, 1, 1, 1, [
 '############X..X####',
 '#..........G.......#',
 '#..........G6......#',
 '#..........GGGGGKGG#',
 '#..............GKGG#',
 '#..............GKGG#',
 '#..............GKGG#',
 '#..............GKGG#',
 '...............GQGG#',
 '...k...........GKGG#',
 '###########XXXXXXXX#',
 '####################']),
room('icicles', 'Icicle Cave', 'icicles', 0, 0, 1, 2, [
 '####################',
 '#......K.......G...#',
 '#......K.......G...#',
 '#....Q.K.......G...#',
 '#..KKKKK.......G...#',
 'I..I...K.....*.G...#',
 'I..I...GGGGGGGGG...#',
 'I..I...............#',
 'I..I................',
 'I..I.............k..',
 'I..I^^^^^^^^^^^^####',
 'I..I################',
 'I..I################',
 'I..I################',
 'I...*###############',
 'I.II################',
 'I.!I################',
 'I..I################',
 'II.I################',
 'I!.I################',
 'I..I################',
 'I.II################',
 'I.!I################',
 'I..I################']),
room('summit', 'Snowy Summit', 'summit', 1, 0, 1, 1, [
 '####################',
 '#..................#',
 '#.............m..*.#',
 '#........XX.....GGG#',
 '#........XX.....GGG#',
 '#........XX.....GGG#',
 '#....m...XX.....GGG#',
 '#........XX.....GGG#',
 '.........XX.........',
 '...k.....XX.........',
 '####^^^^^^^^^^^^####',
 '####################']),
room('igloo', 'The Igloo', 'igloo', 2, 0, 1, 1, [
 '####################',
 '#..................#',
 '#...II..II.......Q.#',
 '#..I......I.X..XGGG#',
 '#..I%%%%%%I.X..X...#',
 '#..I......I.X..X...#',
 '#..I......I.X..X...#',
 '#..IIK%%%%I.X..X...#',
 '...I*K....I.*..X....',
 '...I%%%%%%I.X..X..k.',
 '#.........##X..X####',
 '############X..X####']),
room('glacier', 'The Ice Wall', 'glacier', 3, 0, 1, 2, [
 '####################',
 '#..................#',
 '#................u.#',
 '#..............IIII#',
 '#..............IIII#',
 '#..............IIII#',
 '#..G..*.G......IIII#',
 '#..G....G......IIII#',
 '...G....G......IIII#',
 '...G....G......IIII#',
 '###G....G..k...IIII#',
 '###G....G######IIII#',
 '###GQ...G###########',
 '###IXXXXI###########',
 '###IXXXXI###########',
 '###IQ...I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########',
 '###I....I###########']),
]

put_rooms(CORE, 10,
          "World 10: Snow Day (reworked).  Q = snow globe: touch it to swap the weather everywhere.  While it snows, "
          "X (pond water) is ice and K (icicles and snow) hangs solid; while the sun is out X is water and K is gone.  "
          "I = ice that never melts: slippery, and only the mittens (6) can climb it", R)
print('ok')
