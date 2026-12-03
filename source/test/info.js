// Room summary for one world: every scrap and tool with its room, plus any mismatched openings between rooms.
// Usage: WORLD=n node test/info.js
const C = require('../src/core.js');
const wi = Number(process.env.WORLD || 1) - 1, W = C.WORLDS[wi], w = C.buildWorld(W.rooms, W), T = 16;
console.log(`World ${wi + 1} ${W.name}: ${w.W}x${w.H} tiles, ${w.scrapN} scraps, ${w.bookN} bookmarks, ${w.bolts.length} bolts, ${w.doors.length} doors`);
for (const e of w.ents.filter(e => e.k === 'scrap' || e.k === 'power')) { const r = w.rooms[e.room]; console.log('  ', (e.k === 'scrap' ? 's' + e.id : e.pw).padEnd(10), r.id.padEnd(10), 'col', Math.floor(e.x / T) - r.x0, 'row', Math.floor(e.y / T) - r.y0); }
const solid = new Set([1, 8, 13]), at = (x, y) => w.tiles[y * w.W + x];
const roomOf = (x, y) => w.cellRoom[Math.floor(y / 12) * w.GW + Math.floor(x / 20)];
let bad = 0;
for (let y = 0; y < w.H; y++) for (let x = 0; x < w.W; x++) {
  const a = at(x, y);
  if ((x === 0 || y === 0 || x === w.W - 1 || y === w.H - 1) && !solid.has(a)) { bad++; console.log('   open world edge at', x, y); }
  if (x % 20 === 19 && x + 1 < w.W && roomOf(x, y) !== roomOf(x + 1, y) && solid.has(a) !== solid.has(at(x + 1, y))) { bad++; console.log('   side opening mismatch at', x, y); }
  if (y % 12 === 11 && y + 1 < w.H && roomOf(x, y) !== roomOf(x, y + 1) && solid.has(a) !== solid.has(at(x, y + 1))) { bad++; console.log('   floor/ceiling opening mismatch at', x, y); }
}
console.log(bad ? `${bad} opening problems` : 'openings line up');
