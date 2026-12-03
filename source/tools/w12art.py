"""World 12: Outer Space art, sound and UI, and the finale.  Run once after w12.py."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
M = ROOT + '/src/music.js'

PICTURE12 = r'''  function paintPicture12(c) {
    // outer space: the very last drawing
    const g = c.createLinearGradient(0, 0, 0, 150); g.addColorStop(0, '#0f1330'); g.addColorStop(1, '#2a2660'); c.fillStyle = g; c.fillRect(0, 0, PIC.W, PIC.H);
    const sr = mulberry(1212);
    for (let i = 0; i < 70; i++) { c.fillStyle = `rgba(255,248,220,${0.5 + sr() * 0.5})`; c.beginPath(); c.arc(sr() * 240, sr() * 112, 0.5 + sr() * 1, 0, 7); c.fill(); }
    const ng = c.createRadialGradient(70, 44, 4, 70, 44, 64); ng.addColorStop(0, 'rgba(220,120,220,.35)'); ng.addColorStop(1, 'rgba(220,120,220,0)'); c.fillStyle = ng; c.fillRect(0, 0, 150, 112);
    // a ringed planet
    c.save(); c.translate(186, 40);
    c.strokeStyle = '#f2c230'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 34, 9, -0.3, Math.PI, Math.PI * 2); c.stroke();
    c.fillStyle = '#e88a4a'; c.beginPath(); c.arc(0, 0, 18, 0, 7); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.22)'; c.beginPath(); c.ellipse(-4, -6, 10, 3, -0.3, 0, 7); c.fill();
    c.strokeStyle = '#f2c230'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 34, 9, -0.3, 0, Math.PI); c.stroke();
    c.restore();
    // home, far away
    c.fillStyle = '#3f7be0'; c.beginPath(); c.arc(30, 28, 9, 0, 7); c.fill();
    c.fillStyle = '#4bb36a'; c.beginPath(); c.ellipse(27, 26, 4, 3, 0.4, 0, 7); c.ellipse(33, 31, 3, 2, -0.3, 0, 7); c.fill();
    c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.beginPath(); c.arc(30, 28, 9, 0, 7); c.stroke();
    // the moon underfoot
    c.fillStyle = '#c9cbd8'; c.beginPath(); c.moveTo(0, 116); c.quadraticCurveTo(120, 100, 240, 114); c.lineTo(240, 150); c.lineTo(0, 150); c.closePath(); c.fill();
    c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.beginPath(); c.moveTo(0, 116); c.quadraticCurveTo(120, 100, 240, 114); c.stroke();
    for (const [cx, cy, rd] of [[40, 128, 10], [150, 126, 7], [206, 136, 9], [96, 140, 5]]) { c.fillStyle = '#a9abbd'; c.beginPath(); c.ellipse(cx, cy, rd, rd * 0.4, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(46,45,53,.5)'; c.lineWidth = 0.8; c.stroke(); }
    // a red and white rocket
    c.save(); c.translate(60, 92);
    c.fillStyle = '#e2554b'; c.beginPath(); c.moveTo(-9, 10); c.lineTo(-15, 18); c.lineTo(-8, 18); c.closePath(); c.moveTo(9, 10); c.lineTo(15, 18); c.lineTo(8, 18); c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.stroke();
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(11, -14, 9, 16); c.lineTo(-9, 16); c.quadraticCurveTo(-11, -14, 0, -30); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#e2554b'; c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(6, -24, 7.4, -18); c.lineTo(-7.4, -18); c.quadraticCurveTo(-6, -24, 0, -30); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#7fc6ff'; c.beginPath(); c.arc(0, -6, 4, 0, 7); c.fill(); c.stroke();
    c.restore();
    // a flag with a heart on it
    c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.beginPath(); c.moveTo(118, 106); c.lineTo(118, 78); c.stroke();
    c.fillStyle = '#ffffff'; c.fillRect(118, 78, 18, 11); c.lineWidth = 0.9; c.strokeRect(118, 78, 18, 11);
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(127, 87); c.bezierCurveTo(122, 84, 123, 80.5, 125, 81); c.bezierCurveTo(126, 81, 127, 82, 127, 83); c.bezierCurveTo(127, 82, 128, 81, 129, 81); c.bezierCurveTo(131, 80.5, 132, 84, 127, 87); c.fill();
    // the doodle in moon boots, waving, with its notebook full of drawings again
    c.fillStyle = COL.hilite; c.fillRect(146, 88, 13, 15); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(146.6, 88.6, 11.8, 13.8);
    c.fillStyle = COL.graphite; c.fillRect(150.5, 92.5, 1.5, 2.2); c.fillRect(154, 92.5, 1.5, 2.2);
    c.lineWidth = 0.9; c.beginPath(); c.arc(153, 96.4, 2.2, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.beginPath(); c.moveTo(159, 92); c.lineTo(164, 85); c.stroke();
    c.fillStyle = '#c9ced8'; for (const bx of [146, 154]) { c.fillRect(bx, 103, 6, 4); c.strokeRect(bx, 103, 6, 4); }
    c.save(); c.translate(168, 98); c.rotate(-0.08);
    c.fillStyle = '#ffffff'; c.fillRect(0, 0, 14, 10); c.fillRect(14, 0, 14, 10); c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.strokeRect(0, 0, 14, 10); c.strokeRect(14, 0, 14, 10);
    const th = ['#3f7be0', '#e2554b', '#4bb36a', '#f2c230', '#9b6ef0', '#ff8cc6'];
    for (let i = 0; i < 6; i++) { c.fillStyle = th[i]; c.fillRect(2 + (i % 3) * 4 + (i >= 3 ? 14 : 0) - (i >= 3 ? 12 : 0) + (i >= 3 ? 12 : 0), 2 + (i >= 3 ? 4 : 0), 3, 3); }
    c.restore();
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

SPACE_PAPER = r'''    } else if (SPACE.includes(st)) {
      // deep space: a field of stars, then a sight for each place
      for (let i = 0; i < w * h / 180; i++) { c.fillStyle = `rgba(255,248,225,${0.2 + rr() * 0.6})`; c.beginPath(); c.arc(x + rr() * w, y + rr() * h, 0.4 + rr() * 0.9, 0, 7); c.fill(); }
      if (st === 'nebula') for (const [fx, fy, rad, col] of [[0.2, 0.4, 120, '220,120,220'], [0.55, 0.3, 140, '120,140,240'], [0.85, 0.6, 110, '240,140,160']]) { const g = c.createRadialGradient(x + w * fx, y + h * fy, 6, x + w * fx, y + h * fy, rad); g.addColorStop(0, `rgba(${col},.28)`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(x, y, w, h); }
      if (st === 'ringplanet') { const px2 = x + w * 0.62, py2 = y + 66; c.strokeStyle = 'rgba(242,194,48,.35)'; c.lineWidth = 4; c.beginPath(); c.ellipse(px2, py2, 70, 16, -0.25, 0, 7); c.stroke(); c.fillStyle = 'rgba(232,138,74,.35)'; c.beginPath(); c.arc(px2, py2, 34, 0, 7); c.fill(); }
      if (st === 'craters' || st === 'launchpad' || st === 'moonbase' || st === 'comet') { c.fillStyle = 'rgba(200,202,216,.12)'; c.fillRect(x, y + h - 60, w, 60); for (let i = 0; i < 6; i++) { c.strokeStyle = 'rgba(200,202,216,.2)'; c.lineWidth = 1; c.beginPath(); c.ellipse(x + rr() * w, y + h - 46 + rr() * 10, 10 + rr() * 14, 3, 0, 0, 7); c.stroke(); } }
      if (st === 'launchpad') { c.strokeStyle = 'rgba(200,200,220,.18)'; c.lineWidth = 1.2; c.strokeRect(x + 200, y + 20, 30, h - 70); for (let gy = y + 20; gy < y + h - 50; gy += 15) { c.beginPath(); c.moveTo(x + 200, gy); c.lineTo(x + 230, gy + 15); c.moveTo(x + 230, gy); c.lineTo(x + 200, gy + 15); c.stroke(); } }
      if (st === 'moonbase') for (const [dx, dr] of [[60, 34], [140, 22]]) { c.fillStyle = 'rgba(180,220,255,.13)'; c.beginPath(); c.arc(x + dx, y + h - 60, dr, Math.PI, 0); c.fill(); }
      if (st === 'comet') { const cx = x + w * 0.78, cy = y + 40, g = c.createLinearGradient(cx, cy, cx - 160, cy + 50); g.addColorStop(0, 'rgba(180,230,255,.45)'); g.addColorStop(1, 'rgba(180,230,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(cx, cy - 6); c.lineTo(cx - 160, cy + 40); c.lineTo(cx - 160, cy + 62); c.lineTo(cx, cy + 6); c.closePath(); c.fill(); c.fillStyle = 'rgba(230,248,255,.8)'; c.beginPath(); c.arc(cx, cy, 6, 0, 7); c.fill(); }
      if (st === 'asteroids') for (let i = 0; i < 7; i++) { const ax = x + rr() * w, ay = y + 20 + rr() * (h - 60), ar = 8 + rr() * 14; c.fillStyle = 'rgba(150,140,130,.2)'; c.beginPath(); for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2, rd = ar * (0.7 + rr() * 0.4); k ? c.lineTo(ax + Math.cos(a) * rd, ay + Math.sin(a) * rd) : c.moveTo(ax + Math.cos(a) * rd, ay + Math.sin(a) * rd); } c.closePath(); c.fill(); }
      if (st === 'capsule') { c.strokeStyle = 'rgba(180,200,240,.25)'; c.lineWidth = 2; for (const px2 of [x + 50, x + 270]) { c.beginPath(); c.arc(px2, y + 100, 14, 0, 7); c.stroke(); } c.lineWidth = 1; for (let gy = y + 70; gy < y + h - 40; gy += 20) { c.beginPath(); c.moveTo(x + 20, gy); c.lineTo(x + 100, gy); c.moveTo(x + 220, gy); c.lineTo(x + 300, gy); c.stroke(); } }
      if (st === 'satellite') { const sx = x + w * 0.55, sy = y + 60; c.fillStyle = 'rgba(200,200,215,.18)'; c.fillRect(sx - 10, sy - 8, 20, 16); c.fillStyle = 'rgba(120,170,255,.2)'; c.fillRect(sx - 64, sy - 6, 48, 12); c.fillRect(sx + 16, sy - 6, 48, 12); c.strokeStyle = 'rgba(200,220,255,.2)'; c.lineWidth = 0.8; for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(sx - 64 + k * 8, sy - 6); c.lineTo(sx - 64 + k * 8, sy + 6); c.moveTo(sx + 16 + k * 8, sy - 6); c.lineTo(sx + 16 + k * 8, sy + 6); c.stroke(); } }
      if (st === 'stars') { const gx2 = x + w * 0.5, gy2 = y + 90; c.strokeStyle = 'rgba(200,190,255,.2)'; c.lineWidth = 3; for (const arm of [0, Math.PI]) { c.beginPath(); for (let t = 0; t < 9; t += 0.2) { const rd = t * 6, a = t * 0.7 + arm; const px2 = gx2 + Math.cos(a) * rd, py2 = gy2 + Math.sin(a) * rd * 0.5; t ? c.lineTo(px2, py2) : c.moveTo(px2, py2); } c.stroke(); } }
'''

SPACE_FUNCS = r'''  function crystals(c, x, y, tx) {
    // sharp space crystals, growing up from the bottom of a tile
    const cc = [['#b08cff', '#6f4fd0'], ['#7fe0ff', '#3a9cc8']];
    for (let i = 0; i < 3; i++) {
      const [col, dk] = cc[(tx + i) % 2], bx = x + 2 + i * 4.5, h2 = 8 + ((tx * 3 + i) % 3) * 2;
      c.fillStyle = col; c.beginPath(); c.moveTo(bx, y + T); c.lineTo(bx + 1, y + T - h2 + 2); c.lineTo(bx + 2.5, y + T - h2); c.lineTo(bx + 4, y + T - h2 + 2); c.lineTo(bx + 5, y + T); c.closePath(); c.fill();
      c.strokeStyle = dk; c.lineWidth = 0.7; c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.moveTo(bx + 1.6, y + T - 1); c.lineTo(bx + 2.2, y + T - h2 + 3); c.stroke();
    }
  }
  function paintSpikesDn(c, r) {
    // spikes hanging from a ceiling (World 12)
    const W = world.W, tl = world.tiles;
    for (let ty = r.y0; ty < r.y0 + r.th; ty++) for (let tx = r.x0; tx < r.x0 + r.tw; tx++) {
      if (tl[ty * W + tx] !== 17) continue;
      const x = tx * T, y = ty * T;
      c.save(); c.translate(0, 2 * y + T); c.scale(1, -1); crystals(c, x, y, tx); c.restore();
    }
  }
  function drawTwinkle(c, camX, camY, VW, VH, frame) {
    // a few stars twinkling
    world.rooms.forEach((r, ri) => {
      if (r.px >= camX + VW || r.px + r.pw <= camX || r.py >= camY + VH || r.py + r.ph <= camY) return;
      const rr = mulberry(ri * 389 + 5), n = Math.round(r.pw * r.ph / 4500);
      for (let i = 0; i < n; i++) {
        const sx = r.px + rr() * r.pw, sy = r.py + rr() * r.ph, ph = rr() * 6.28, a = Math.max(0, Math.sin(frame * 0.04 + ph));
        if (a < 0.25) continue;
        const k = 1.4 + a * 1.6; c.strokeStyle = `rgba(255,250,220,${a * 0.85})`; c.lineWidth = 0.7;
        c.beginPath(); c.moveTo(sx - k, sy); c.lineTo(sx + k, sy); c.moveTo(sx, sy - k); c.lineTo(sx, sy + k); c.stroke();
      }
    });
  }
  function drawSpaceEnemy(c, e, frame) {
    const f = e.type === 'crawl' ? (e.vx > 0 ? 1 : -1) : (Math.sin(e.t * 0.05) > 0 ? 1 : -1);
    if (e.type === 'crawl') {
      // a little one-eyed alien, filling its 12x8 box
      const cx = e.x + e.w / 2, by = e.y + e.h, bob = Math.abs(Math.sin(frame * 0.2)) * 0.6;
      c.fillStyle = '#7ed36b'; c.beginPath(); c.moveTo(e.x + 0.5, by); c.quadraticCurveTo(e.x, e.y + 1 - bob, cx, e.y + 0.5 - bob); c.quadraticCurveTo(e.x + e.w, e.y + 1 - bob, e.x + e.w - 0.5, by); c.closePath(); c.fill();
      c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
      c.fillStyle = '#ffffff'; c.beginPath(); c.arc(cx + f * 1.2, e.y + 3.8 - bob, 2.2, 0, 7); c.fill(); c.stroke();
      c.fillStyle = COL.graphite; c.beginPath(); c.arc(cx + f * 1.9, e.y + 3.8 - bob, 1, 0, 7); c.fill();
      c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.beginPath(); c.moveTo(e.x + 3, by); c.lineTo(e.x + 2.4, by - 0.1); c.moveTo(e.x + e.w - 3, by); c.lineTo(e.x + e.w - 2.4, by - 0.1); c.stroke();
    } else {
      // a tiny flying saucer, inside its 10x10 box
      const cx = e.x + e.w / 2, cy = e.y + 6;
      c.fillStyle = 'rgba(150,230,255,.9)'; c.beginPath(); c.arc(cx, cy - 1, 2.8, Math.PI, 0); c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.stroke();
      c.fillStyle = '#7ed36b'; c.beginPath(); c.arc(cx + f * 0.4, cy - 1.6, 1, 0, 7); c.fill();
      c.fillStyle = '#b8bccb'; c.beginPath(); c.ellipse(cx, cy, 5, 1.8, 0, 0, 7); c.fill(); c.stroke();
      const lc = ['#e2554b', '#f2c230', '#4bb36a'];
      for (let k = 0; k < 3; k++) { c.fillStyle = lc[(k + Math.floor(frame / 8)) % 3]; c.beginPath(); c.arc(cx - 3 + k * 3, cy + 0.4, 0.7, 0, 7); c.fill(); }
    }
  }
'''

CRYSTAL_SPIKES = r'''      if (theme().spikes === 'crystals') { crystals(c, x, y, tx); continue; }
'''

BOOTS_DRAW = r'''    if (s.powers.boots && theme().space) {
      // chunky moon boots
      c.save(); c.fillStyle = '#d6dae4'; c.strokeStyle = COL.graphite; c.lineWidth = 0.7;
      for (const bx of [p.x + 1.5, p.x + p.w - 5.5]) { c.fillRect(bx, p.y + p.h - 4.2, 4, 3.4); c.strokeRect(bx, p.y + p.h - 4.2, 4, 3.4); }
      c.fillStyle = '#7fe0ff'; for (const bx of [p.x + 1.5, p.x + p.w - 5.5]) c.fillRect(bx + 0.3, p.y + p.h - 1.9, 3.4, 0.9);
      c.restore();
    }
'''

BOOTS_ICON = r'''    } else if (pw === 'boots') {
      // a pair of chunky moon boots
      for (const ox of [1, 7.2]) {
        c.fillStyle = '#e8ebf2'; c.beginPath(); c.moveTo(ox, 2); c.lineTo(ox + 4.4, 2); c.lineTo(ox + 4.6, 9); c.lineTo(ox + 5.6, 9.6); c.lineTo(ox + 5.6, 12.6); c.lineTo(ox, 12.6); c.closePath(); c.fill(); c.stroke();
        c.fillStyle = '#7fe0ff'; c.fillRect(ox, 11, 5.6, 1.6); c.strokeRect(ox, 11, 5.6, 1.6);
        c.fillStyle = '#d64538'; c.fillRect(ox + 0.6, 4, 3.4, 1.4);
      }
'''

patch(G, [
    ("    { solid: '#f1c9d6', spikes: 'candles', enemy: 'party', mapBg: '#fff4f7', gloss: 'party', confetti: true },\n",
     "    { solid: '#f1c9d6', spikes: 'candles', enemy: 'party', mapBg: '#fff4f7', gloss: 'party', confetti: true },\n"
     "    { solid: '#9497ae', spikes: 'crystals', enemy: 'space', mapBg: '#eceaf6', twinkle: true, space: true },\n"),
    ("  const PARTY = [", "  const SPACE = ['launchpad', 'craters', 'moonbase', 'comet', 'asteroids', 'capsule', 'satellite', 'stars', 'ringplanet', 'nebula'];\n  const PARTY = ["),
    ("[9, 4, 11, 1, 7, 2, 10, 5, 0, 8, 3, 6]]; // scrap id", "[9, 4, 11, 1, 7, 2, 10, 5, 0, 8, 3, 6], [6, 1, 9, 3, 11, 5, 0, 8, 2, 10, 4, 7]]; // scrap id"),
    ("buildPieces(1111)];", "buildPieces(1111), buildPieces(1212)];"),
    ("paintPicture10, paintPicture11];", "paintPicture10, paintPicture11, paintPicture12];"),
    ("  const PAINTERS = [", PICTURE12 + "  const PAINTERS = ["),
    ("    // world 11: birthday party\n",
     "    // world 12: outer space\n"
     "    launchpad: [['note', 1.5, 1.9, 'outer space! the last 12 scraps'], ['note', 1.5, 2.85, 'no air up here, so no gliding']],\n"
     "    craters: [['note', 8, 1.2, 'mind the craters']],\n"
     "    moonbase: [['note', 10, 1.2, 'moon base']],\n"
     "    comet: [['note', 9, 1.2, 'make a wish!'], ['note', 9.4, 7.2, 'space crystals are sharp']],\n"
     "    asteroids: [['note', 12.6, 1.9, 'what are these boots?']],\n"
     "    capsule: [['note', 12.6, 4.9, 'too tall to climb,'], ['note', 12.6, 5.85, 'too far to jump']],\n"
     "    satellite: [['note', 7, 1.2, 'beep... beep...']],\n"
     "    stars: [['note', 7.5, 2.2, 'among the stars'], ['note', 1.5, 18.9, 'the top is a long way up']],\n"
     "    ringplanet: [['note', 1.5, 7.2, 'walk on the ceiling!']],\n"
     "    nebula: [['note', 4, 6.2, 'the floor is all crystals:'], ['note', 4, 7.15, 'try the ceiling']],\n"
     "    // world 11: birthday party\n"),
    ("ceiling: '#f6f0ff' }[st]",
     "ceiling: '#f6f0ff', launchpad: '#1b2140', craters: '#1d1f38', moonbase: '#1a2038', comet: '#1c1d3a', asteroids: '#1e1b36', capsule: '#1b2240', satellite: '#191f3c', stars: '#141834', ringplanet: '#1a1838', nebula: '#1e1638' }[st]"),
    ("    } else if (PARTY.includes(st)) {\n", SPACE_PAPER + "    } else if (PARTY.includes(st)) {\n"),
    ("'drain', 'pipes', 'lights', ...NIGHT]", "'drain', 'pipes', 'lights', ...SPACE, ...NIGHT]"),
    ("      if (theme().spikes === 'candles') {\n", CRYSTAL_SPIKES + "      if (theme().spikes === 'candles') {\n"),
    ("paintRulers(c, r); paintSpikes(c, r);", "paintRulers(c, r); paintSpikes(c, r); paintSpikesDn(c, r);"),
    ("  function drawConfetti(c, camX, camY, VW, VH, frame) {\n", SPACE_FUNCS + "  function drawConfetti(c, camX, camY, VW, VH, frame) {\n"),
    ("    if (theme().enemy === 'party') { drawPartyEnemy(c, e, frame); return; }\n",
     "    if (theme().enemy === 'party') { drawPartyEnemy(c, e, frame); return; }\n    if (theme().enemy === 'space') { drawSpaceEnemy(c, e, frame); return; }\n"),
    ("    if (theme().confetti && !REDUCED) drawConfetti(c, camX, camY, VW, VH, frame);\n",
     "    if (theme().confetti && !REDUCED) drawConfetti(c, camX, camY, VW, VH, frame);\n    if (theme().twinkle && !REDUCED) drawTwinkle(c, camX, camY, VW, VH, frame);\n"),
    ("    if (s.layer === 1) { c.fillStyle = 'rgba(212,71,61,.07)'; c.fillRect(camX, camY, VW, VH); }",
     "    if (s.layer === 1 && !world.noAir) { c.fillStyle = 'rgba(212,71,61,.07)'; c.fillRect(camX, camY, VW, VH); }"),
    # the doodle, upside down when gravity is flipped
    ("    const blink = p.inv > 0 && Math.floor(p.inv / 4) % 2 === 0;\n",
     "    const gflip = p.gf < 0; // moon boots: draw the doodle upside down while gravity points up\n    if (gflip) { c.save(); c.translate(0, 2 * p.y + p.h); c.scale(1, -1); }\n    const blink = p.inv > 0 && Math.floor(p.inv / 4) % 2 === 0;\n"),
    ("    // eraser: the pink block is exactly what it touches\n", "    if (gflip) c.restore();\n    // eraser: the pink block is exactly what it touches\n"),
    ("    if (s.powers.balloon && (theme().confetti || p.float)) {\n", BOOTS_DRAW + "    if (s.powers.balloon && (theme().confetti || p.float)) {\n"),
    ("        else if (code === 3) { c.fillStyle = COL.spike; c.fillRect(tx, ty + 0.45, 1, 0.55); continue; }\n",
     "        else if (code === 3) { c.fillStyle = COL.spike; c.fillRect(tx, ty + 0.45, 1, 0.55); continue; }\n        else if (code === 17) { c.fillStyle = COL.spike; c.fillRect(tx, ty, 1, 0.55); continue; }\n"),
    ("const chip = $('layerChip'); chip.hidden = !s.powers.flip; chip.innerHTML = (s.layer ? 'Back' : 'Front') + '<span class=\"chiplong\"> of page</span>'; chip.classList.toggle('back', s.layer === 1);",
     "const chip = $('layerChip'); chip.hidden = world.noAir ? !s.powers.boots : !s.powers.flip; chip.innerHTML = world.noAir ? (s.layer ? 'Upside down' : 'Right way up') : (s.layer ? 'Back' : 'Front') + '<span class=\"chiplong\"> of page</span>'; chip.classList.toggle('back', s.layer === 1);"),
    ("    } else if (pw === 'balloon') {\n", BOOTS_ICON + "    } else if (pw === 'balloon') {\n"),
    ("    balloon: { name: 'The Balloon',",
     "    boots: { name: 'Moon Boots', how: 'Out in space, these boots flip gravity! Stand on something and press Flip: you fall up, land on the ceiling and walk around upside down. Press Flip again while standing to fall back down. There is no air up here, so the paper airplane and the balloon will not work.', kb: 'Press F while standing to flip gravity.', touch: 'Tap Flip while standing to flip gravity.' },\n    balloon: { name: 'The Balloon',"),
    ("    if (here('balloon')) items.push(['Hold Space', 'in midair: float up', P.balloon]);\n",
     "    if (here('balloon')) items.push(['Hold Space', 'in midair: float up', P.balloon]);\n    if (here('boots')) items.push(['F', 'standing: flip gravity', P.boots]);\n"),
    ("      ...(toolSeen('balloon') ? [[P.balloon,",
     "      ...(toolSeen('boots') ? [[P.boots, 'Flip gravity', (t ? 'tap Flip' : 'F') + ' while standing, out in space']] : []),\n      ...(toolSeen('balloon') ? [[P.balloon,"),
    ("ceiling: 'breeze' };",
     "ceiling: 'breeze',\n    launchpad: 'orbit', craters: 'orbit', moonbase: 'orbit', comet: 'orbit', asteroids: 'orbit', capsule: 'orbit', satellite: 'orbit', stars: 'orbit', ringplanet: 'orbit', nebula: 'orbit' };"),
    ("      float() {", "      gflip() { tone(260, 620, 0.22, 'sine', 0.06); tone(520, 1240, 0.18, 'triangle', 0.03, 0.04); },\n      float() {"),
    ("      case 'float':",
     "      case 'gflip': SFX.play('gflip'); renderHud(); burst(cx, s.layer ? p.y : fy, 10, { cols: ['#7fe0ff', '#b08cff', '#ffffff'], kind: 'spark', size: 1.6, sp: 1.2, g: 0, life: 20 }); break;\n"
     "      case 'gflipNo': SFX.play('nope'); if (!s.powers.boots && !flipHinted) { flipHinted = true; toast('Out here in space, the page will not flip.', 2400); } break;\n"
     "      case 'float':"),
    ("waterHinted = false, shadowHinted = false, iceHinted = false;", "waterHinted = false, shadowHinted = false, iceHinted = false, flipHinted = false, airHinted = false;"),
    ("shadowHinted = false; iceHinted = false; }", "shadowHinted = false; iceHinted = false; flipHinted = false; airHinted = false; }"),
    ("    // trying to tape onto ice in the snow gets explained once\n",
     "    // trying to glide or float in space gets explained once\n"
     "    if (world.noAir && !airHinted && !s.dead && held.jump && !s.p.onGround && s.p.vy * (s.p.gf || 1) > 1 && (s.powers.plane || s.powers.balloon)) { airHinted = true; toast('No air in space, so the paper airplane and the balloon do not work up here.', 3000); }\n"
     "    // trying to tape onto ice in the snow gets explained once\n"),
])

patch(M, [
    ("  party: {",
     "  orbit: {\n"
     "    title: 'Orbit', bpm: 84, div: 2, barLen: 8, swing: 0,\n"
     "    chords: 'Em C G D Em C Am B7 C D G Em Am C B7 Em',\n"
     "    lead: { inst: 'whistle', vol: 0.22, notes: `\n"
     "      B4 - - - E5 - G5 - | C5 - - - E5 - G5 - | D5 - - - G5 - B5 - | A5 - - - F#5 - D5 - |\n"
     "      E5 - - - B5 - - - | C6 - - - G5 - E5 - | A5 - - - C6 - E6 - | D#6 - - - B5 - - - |\n"
     "      C6 - - - G5 - E5 - | D6 - - - A5 - F#5 - | G5 - - - B5 - D6 - | E6 - - - B5 - G5 - |\n"
     "      A5 - - - E5 - C5 - | C6 - - - G5 - E5 - | F#5 - - - A5 - D#5 - | E5 - - - - - - - ` },\n"
     "    bass: { inst: 'bass', vol: 0.2, bar: 'R - - - F - - -' },\n"
     "    arp: { inst: 'box', vol: 0.07, bar: 'R F O F T F O F' },\n"
     "    drums: { div: 2, vol: 0.3, seq: 'A A A F A A A F A A A F A A A F', pats: { A: 'k.......', F: 'k...r...' } },\n"
     "  },\n"
     "  party: {"),
])
print('ok')
