"""World 11: Birthday Party art, sound and UI.  Run once after w11.py."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
M = ROOT + '/src/music.js'

PICTURE11 = r'''  function paintPicture11(c) {
    // the birthday party
    c.fillStyle = '#fff1f5'; c.fillRect(0, 0, PIC.W, PIC.H);
    const dc = ['rgba(255,140,198,.3)', 'rgba(127,198,255,.32)', 'rgba(255,213,74,.35)'];
    for (let gy = 8, row = 0; gy < 124; gy += 16, row++) for (let gx = 8 + (row % 2) * 8; gx < 240; gx += 16) { c.fillStyle = dc[(row + gx / 16) % 3 | 0]; c.beginPath(); c.arc(gx, gy, 2.2, 0, 7); c.fill(); }
    // bunting
    const fc = ['#e2554b', '#3f7be0', '#f2c230', '#4bb36a', '#9b6ef0'];
    for (const [x0, x1] of [[0, 120], [120, 240]]) {
      c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.beginPath(); c.moveTo(x0, 8); c.quadraticCurveTo((x0 + x1) / 2, 30, x1, 8); c.stroke();
      for (let k = 0; k < 8; k++) { const t = (k + 0.5) / 8, fx = x0 + t * (x1 - x0), fy = 8 + 22 * 2 * t * (1 - t); c.fillStyle = fc[k % 5]; c.beginPath(); c.moveTo(fx - 5, fy); c.lineTo(fx + 5, fy); c.lineTo(fx, fy + 10); c.closePath(); c.fill(); c.stroke(); }
    }
    // the floor
    c.fillStyle = '#e8c9a0'; c.fillRect(0, 124, 240, 26); c.strokeStyle = 'rgba(120,85,50,.35)'; for (let x = 0; x < 240; x += 26) { c.beginPath(); c.moveTo(x, 124); c.lineTo(x - 10, 150); c.stroke(); }
    c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.beginPath(); c.moveTo(0, 124); c.lineTo(240, 124); c.stroke();
    // the table and its cake
    c.fillStyle = '#7fc6ff'; c.beginPath(); c.moveTo(56, 104); c.lineTo(184, 104); c.lineTo(184, 118);
    for (let x = 184; x > 56; x -= 8) c.quadraticCurveTo(x - 4, 123, x - 8, 118);
    c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.stroke();
    c.fillStyle = '#ffffff'; for (let x = 64; x < 180; x += 16) { c.beginPath(); c.arc(x, 110, 1.6, 0, 7); c.fill(); }
    const tier = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x, y, w, h); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.strokeRect(x, y, w, h); c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(x, y); for (let k = 0; k <= w; k += 6) c.quadraticCurveTo(x + k + 3, y + 5, x + k + 6, y); c.lineTo(x + w, y); c.closePath(); c.fill(); };
    tier(92, 90, 56, 14, '#ff8cc6'); tier(100, 79, 40, 11, '#ffd54a'); tier(108, 70, 24, 9, '#9be38f');
    for (const cx of [113, 120, 127]) {
      c.fillStyle = ['#7fc6ff', '#ff8cc6', '#e2554b'][(cx - 113) / 7]; c.fillRect(cx - 1.3, 61, 2.6, 9); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.strokeRect(cx - 1.3, 61, 2.6, 9);
      c.fillStyle = '#ffb02e'; c.beginPath(); c.moveTo(cx, 54); c.quadraticCurveTo(cx + 2.4, 58, cx, 60.5); c.quadraticCurveTo(cx - 2.4, 58, cx, 54); c.fill();
    }
    // presents
    const gift = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x, y, w, h); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.strokeRect(x, y, w, h); c.fillStyle = '#ffe27a'; c.fillRect(x + w / 2 - 2, y, 4, h); c.fillRect(x, y + h / 2 - 2, w, 4); c.strokeStyle = '#ffe27a'; c.lineWidth = 1.6; c.beginPath(); c.ellipse(x + w / 2 - 4, y - 2.5, 3.4, 2, -0.4, 0, 7); c.ellipse(x + w / 2 + 4, y - 2.5, 3.4, 2, 0.4, 0, 7); c.stroke(); };
    gift(10, 104, 26, 20, '#e2554b'); gift(36, 110, 18, 14, '#4bb36a'); gift(16, 88, 16, 14, '#3f7be0');
    // a bunch of balloons on the right
    const bal = (x, y, col) => { c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath(); c.moveTo(x, y + 9); c.quadraticCurveTo(x + 4, y + 30, 206, 120); c.stroke(); c.fillStyle = col; c.beginPath(); c.ellipse(x, y, 7, 9, 0, 0, 7); c.fill(); c.lineWidth = 0.9; c.stroke(); c.fillStyle = 'rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(x - 2.4, y - 3.4, 1.6, 2.6, -0.4, 0, 7); c.fill(); };
    bal(196, 52, '#3f7be0'); bal(214, 60, '#f2c230'); bal(204, 72, '#9b6ef0'); bal(222, 80, '#4bb36a');
    // the doodle in a party hat, floating up on a red balloon
    c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath(); c.moveTo(170, 44); c.quadraticCurveTo(168, 34, 172, 26); c.stroke();
    c.fillStyle = '#e2554b'; c.beginPath(); c.ellipse(172, 17, 8, 10, 0, 0, 7); c.fill(); c.lineWidth = 1; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(169, 13, 1.8, 3, -0.4, 0, 7); c.fill();
    c.fillStyle = COL.hilite; c.fillRect(164, 44, 13, 15); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(164.6, 44.6, 11.8, 13.8);
    c.fillStyle = COL.graphite; c.fillRect(168.5, 48.5, 1.5, 2.2); c.fillRect(172, 48.5, 1.5, 2.2);
    c.lineWidth = 0.9; c.beginPath(); c.arc(171, 52.6, 2.2, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.fillStyle = '#9b6ef0'; c.beginPath(); c.moveTo(164, 45); c.lineTo(166.5, 33); c.lineTo(170, 45); c.closePath(); c.fill(); c.lineWidth = 0.8; c.stroke();
    c.fillStyle = '#ffd54a'; c.beginPath(); c.arc(166.5, 33, 1.6, 0, 7); c.fill();
    c.strokeStyle = COL.graphite; c.lineWidth = 0.9; c.beginPath(); c.moveTo(166, 58); c.lineTo(165, 62); c.moveTo(175, 58); c.lineTo(176, 62); c.stroke();
    // confetti
    const sr = mulberry(1111), cc = ['#e2554b', '#3f7be0', '#f2c230', '#4bb36a', '#9b6ef0', '#ff8cc6'];
    for (let i = 0; i < 40; i++) { c.save(); c.translate(sr() * 240, 30 + sr() * 90); c.rotate(sr() * 6); c.fillStyle = cc[i % 6]; c.fillRect(-1.8, -0.9, 3.6, 1.8); c.restore(); }
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

PARTY_PAPER = r'''    } else if (PARTY.includes(st)) {
      const dark = st === 'lights';
      // party wallpaper: pastel polka dots, and bunting along the top
      const dc = dark ? ['rgba(255,140,198,.12)', 'rgba(127,198,255,.12)', 'rgba(255,213,74,.12)'] : ['rgba(255,140,198,.2)', 'rgba(127,198,255,.22)', 'rgba(255,213,74,.25)'];
      for (let gy = y + 10, row = 0; gy < y + h; gy += 22, row++) for (let gx = x + 10 + (row % 2) * 11, i = 0; gx < x + w; gx += 22, i++) { c.fillStyle = dc[(row + i) % 3]; c.beginPath(); c.arc(gx, gy, 3, 0, 7); c.fill(); }
      const fc = ['rgba(226,85,75,.55)', 'rgba(63,123,224,.55)', 'rgba(242,194,48,.65)', 'rgba(79,191,90,.55)', 'rgba(155,110,240,.55)'];
      if (!dark) for (let gx = x; gx < x + w - 10; gx += 80) {
        c.strokeStyle = 'rgba(46,45,53,.3)'; c.lineWidth = 0.8; c.beginPath(); c.moveTo(gx, y + 18); c.quadraticCurveTo(gx + 40, y + 30, gx + 80, y + 18); c.stroke();
        for (let k = 0; k < 6; k++) { const t = (k + 0.5) / 6, fx = gx + t * 80, fy = y + 18 + 24 * t * (1 - t); c.fillStyle = fc[k % 5]; c.beginPath(); c.moveTo(fx - 4.5, fy); c.lineTo(fx + 4.5, fy); c.lineTo(fx, fy + 9); c.closePath(); c.fill(); }
      }
      if (st === 'presents') for (let i = 0; i < 7; i++) { const bw = 18 + rr() * 22, bx = x + 20 + rr() * (w - 60), by = y + 50 + rr() * (h - 90); c.fillStyle = fc[i % 5].replace(/[\d.]+\)$/, '.18)'); c.fillRect(bx, by, bw, bw * 0.8); c.fillStyle = 'rgba(255,226,122,.35)'; c.fillRect(bx + bw / 2 - 2, by, 4, bw * 0.8); }
      if (st === 'balloons' || st === 'ceiling') for (let i = 0; i < 8; i++) { const bx = x + 20 + rr() * (w - 40), by = y + 34 + rr() * (st === 'ceiling' ? 30 : h - 80); c.strokeStyle = 'rgba(46,45,53,.12)'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(bx, by + 10); c.quadraticCurveTo(bx + 5, by + 24, bx, by + 40); c.stroke(); c.fillStyle = fc[i % 5].replace(/[\d.]+\)$/, '.2)'); c.beginPath(); c.ellipse(bx, by, 8, 10, 0, 0, 7); c.fill(); }
      if (st === 'streamers') { const sc2 = ['rgba(255,140,198,.35)', 'rgba(127,198,255,.35)', 'rgba(255,213,74,.4)']; c.lineWidth = 4; for (let i = 0, gx = x + 16; gx < x + w; gx += 26 + rr() * 14, i++) { c.strokeStyle = sc2[i % 3]; c.beginPath(); c.moveTo(gx, y); for (let gy = 0; gy < h * 0.7; gy += 8) c.lineTo(gx + Math.sin(gy / 12 + i) * 5, y + gy); c.stroke(); } }
      if (st === 'games') { c.fillStyle = 'rgba(255,255,255,.6)'; c.fillRect(x + 200, y + 40, 70, 56); c.strokeStyle = 'rgba(46,45,53,.25)'; c.lineWidth = 1; c.strokeRect(x + 200, y + 40, 70, 56); c.fillStyle = 'rgba(160,140,130,.4)'; c.beginPath(); c.ellipse(x + 232, y + 72, 18, 10, 0, 0, 7); c.fill(); c.fillRect(x + 246, y + 56, 8, 14); c.fillRect(x + 220, y + 80, 3, 10); c.fillRect(x + 240, y + 80, 3, 10); }
      if (st === 'curtains') { c.fillStyle = 'rgba(150,200,255,.35)'; c.fillRect(x + 60, y + 30, w - 120, h - 90); c.strokeStyle = 'rgba(120,90,60,.35)'; c.lineWidth = 3; c.strokeRect(x + 60, y + 30, w - 120, h - 90); c.fillStyle = 'rgba(226,85,75,.22)'; c.fillRect(x + 40, y + 24, 34, h - 70); c.fillRect(x + w - 74, y + 24, 34, h - 70); }
      if (st === 'cake') { c.fillStyle = 'rgba(255,255,255,.4)'; for (let gx = x; gx < x + w; gx += 16) { c.beginPath(); c.arc(gx + 8, y + h - 36, 8, 0, Math.PI); c.fill(); } }
      if (dark) {
        // a string of glowing party lights
        for (const ly of [y + 40, y + 120]) {
          c.strokeStyle = 'rgba(200,200,220,.35)'; c.lineWidth = 1; c.beginPath(); c.moveTo(x, ly);
          for (let gx = 0; gx <= w; gx += 8) c.lineTo(x + gx, ly + Math.sin(gx / 40) * 8); c.stroke();
          const bc = ['255,120,140', '120,190,255', '255,220,90', '140,230,140'];
          for (let gx = 12, i = 0; gx < w; gx += 24, i++) { const bx = x + gx, by = ly + Math.sin(gx / 40) * 8 + 4, g2 = c.createRadialGradient(bx, by, 0, bx, by, 12); g2.addColorStop(0, `rgba(${bc[i % 4]},.45)`); g2.addColorStop(1, `rgba(${bc[i % 4]},0)`); c.fillStyle = g2; c.fillRect(bx - 12, by - 12, 24, 24); c.fillStyle = `rgb(${bc[i % 4]})`; c.beginPath(); c.ellipse(bx, by, 2.4, 3.4, 0, 0, 7); c.fill(); }
        }
      }
'''

PARTY_DECOR = r'''      } else if (d[0] === 'gift') {
        const gc = ['rgba(226,85,75,.75)', 'rgba(63,123,224,.75)', 'rgba(79,191,90,.75)'][Math.floor(x / 31) % 3];
        c.fillStyle = gc; c.fillRect(x, y, 12, 10); c.fillStyle = 'rgba(255,226,122,.95)'; c.fillRect(x + 5, y, 2, 10); c.fillRect(x, y + 4, 12, 2);
        c.strokeStyle = 'rgba(255,226,122,.95)'; c.lineWidth = 1; c.beginPath(); c.ellipse(x + 4, y - 1.5, 2.2, 1.4, -0.4, 0, 7); c.ellipse(x + 8, y - 1.5, 2.2, 1.4, 0.4, 0, 7); c.stroke();
      } else if (d[0] === 'pinata') {
        // a striped donkey piñata hanging on a string
        c.strokeStyle = 'rgba(46,45,53,.5)'; c.lineWidth = 0.8; c.beginPath(); c.moveTo(x + 1, r.py); c.lineTo(x + 1, y - 6); c.stroke();
        const pc = ['#ff8cc6', '#7fc6ff', '#ffd54a', '#9be38f'];
        for (let i = 0; i < 4; i++) { c.fillStyle = pc[i]; c.fillRect(x - 8, y - 6 + i * 3, 18, 3); }
        c.strokeStyle = 'rgba(46,45,53,.7)'; c.strokeRect(x - 8, y - 6, 18, 12);
        c.fillStyle = pc[0]; c.fillRect(x + 8, y - 13, 6, 9); c.strokeRect(x + 8, y - 13, 6, 9);
        c.fillStyle = pc[2]; c.fillRect(x + 8, y - 17, 2, 4); c.fillRect(x + 12, y - 17, 2, 4);
        c.fillStyle = pc[1]; for (const lx of [x - 7, x - 3, x + 3, x + 7]) c.fillRect(lx, y + 6, 2.4, 6);
        c.fillStyle = 'rgba(46,45,53,.8)'; c.fillRect(x + 11.5, y - 10.5, 1, 1);
'''

PARTY_FUNCS = r'''  function drawConfetti(c, camX, camY, VW, VH, frame) {
    // confetti drifting down through the party
    const cols = ['#e2554b', '#3f7be0', '#f2c230', '#4bb36a', '#9b6ef0', '#ff8cc6'];
    world.rooms.forEach((r, ri) => {
      if (r.px >= camX + VW || r.px + r.pw <= camX || r.py >= camY + VH || r.py + r.ph <= camY) return;
      const rr = mulberry(ri * 577 + 11), n = Math.round(r.pw * r.ph / 3600);
      for (let i = 0; i < n; i++) {
        const bx = rr() * r.pw, sp = 0.18 + rr() * 0.25, ph = rr() * r.ph, sw = rr() * 6.28;
        const fy = r.py + ((ph + frame * sp) % r.ph), fx = r.px + bx + Math.sin(frame * 0.03 + sw) * 8, rot = frame * 0.05 + sw;
        c.save(); c.translate(fx, fy); c.rotate(rot); c.globalAlpha = 0.8; c.fillStyle = cols[i % cols.length]; c.fillRect(-1.6, -0.8, 3.2, 1.6); c.restore();
      }
    });
  }
  function drawPartyEnemy(c, e, frame) {
    const f = e.type === 'crawl' ? (e.vx > 0 ? 1 : -1) : (Math.sin(e.t * 0.05) > 0 ? 1 : -1);
    if (e.type === 'crawl') {
      // a wobbly green jelly, filling its 12x8 box
      const cx = e.x + e.w / 2, by = e.y + e.h, wob = Math.sin(frame * 0.3) * 0.8;
      c.fillStyle = 'rgba(90,200,110,.92)'; c.beginPath(); c.moveTo(e.x, by); c.lineTo(e.x + 1 - wob, e.y + 2); c.quadraticCurveTo(cx, e.y - 1 + wob, e.x + e.w - 1 + wob, e.y + 2); c.lineTo(e.x + e.w, by); c.closePath(); c.fill();
      c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(e.x + 2.5, e.y + 3.5); c.lineTo(e.x + 2.5, by - 2); c.stroke();
      const fx = cx + f * 1.5;
      c.fillStyle = COL.graphite; c.fillRect(fx - 1.8, e.y + 3.4, 1, 1.4); c.fillRect(fx + 0.8, e.y + 3.4, 1, 1.4);
      c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath(); c.arc(fx, e.y + 5.4, 1.2, 0.1 * Math.PI, 0.9 * Math.PI); c.stroke();
    } else {
      // a wrapped candy, twirling, inside its 10x10 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, a = Math.sin(frame * 0.1) * 0.6;
      c.save(); c.translate(cx, cy); c.rotate(a);
      c.fillStyle = '#ff8cc6'; c.strokeStyle = COL.graphite; c.lineWidth = 0.6;
      for (const sd of [-1, 1]) { c.beginPath(); c.moveTo(sd * 2.6, 0); c.lineTo(sd * 5, -2.4); c.lineTo(sd * 5, 2.4); c.closePath(); c.fill(); c.stroke(); }
      c.beginPath(); c.ellipse(0, 0, 3, 2.7, 0, 0, 7); c.fill(); c.stroke();
      c.strokeStyle = '#ffffff'; c.lineWidth = 0.8; c.beginPath(); c.moveTo(-1.8, -1.8); c.lineTo(0, 2.2); c.moveTo(0.4, -2.4); c.lineTo(2, 1.4); c.stroke();
      c.restore();
      c.fillStyle = COL.graphite; c.fillRect(cx - 1.3 + f * 0.3, cy - 0.7, 0.8, 0.9); c.fillRect(cx + 0.5 + f * 0.3, cy - 0.7, 0.8, 0.9);
    }
  }
'''

CANDLES = r'''      if (theme().spikes === 'candles') {
        // lit birthday candles
        const cc = ['#ff8cc6', '#7fc6ff', '#ffd54a'];
        for (let i = 0; i < 3; i++) {
          const cx = x + 3 + i * 5;
          c.fillStyle = cc[(tx + i) % 3]; c.fillRect(cx - 1.4, y + 7, 2.8, 9); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.strokeRect(cx - 1.4, y + 7, 2.8, 9);
          c.strokeStyle = 'rgba(255,255,255,.85)'; c.beginPath(); c.moveTo(cx - 1.4, y + 10); c.lineTo(cx + 1.4, y + 9); c.moveTo(cx - 1.4, y + 13); c.lineTo(cx + 1.4, y + 12); c.stroke();
          c.fillStyle = '#ffb02e'; c.beginPath(); c.moveTo(cx, y + 1.6); c.quadraticCurveTo(cx + 2.1, y + 4.8, cx, y + 6.6); c.quadraticCurveTo(cx - 2.1, y + 4.8, cx, y + 1.6); c.fill();
          c.fillStyle = '#fff3a0'; c.beginPath(); c.arc(cx, y + 5.2, 0.8, 0, 7); c.fill();
        }
        continue;
      }
'''

PARTY_GLOSS = r'''      if (theme().gloss === 'party') {
        // shiny striped party plastic
        const x = tx * T, y = ty * T, col = ['#ff9fcf', '#8fcfff', '#ffd95e', '#a6e79a'][(tx + ty * 2) & 3];
        c.fillStyle = col; c.fillRect(x, y, T, T);
        c.save(); c.beginPath(); c.rect(x, y, T, T); c.clip();
        c.fillStyle = 'rgba(255,255,255,.4)'; for (let k = -T; k < T; k += 8) { c.beginPath(); c.moveTo(x + k, y + T); c.lineTo(x + k + 3.5, y + T); c.lineTo(x + k + 3.5 + T, y); c.lineTo(x + k + T, y); c.closePath(); c.fill(); }
        c.restore();
        c.strokeStyle = 'rgba(255,255,255,.95)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(x + 3, y + 3); c.lineTo(x + 3, y + 8); c.stroke();
        c.strokeStyle = COL.graphite; c.lineWidth = 1.4; c.beginPath();
        if (at(tx, ty - 1) !== 8) { c.moveTo(x, y + 0.7); c.lineTo(x + T, y + 0.7); }
        if (at(tx, ty + 1) !== 8) { c.moveTo(x, y + T - 0.7); c.lineTo(x + T, y + T - 0.7); }
        if (at(tx - 1, ty) !== 8) { c.moveTo(x + 0.7, y); c.lineTo(x + 0.7, y + T); }
        if (at(tx + 1, ty) !== 8) { c.moveTo(x + T - 0.7, y); c.lineTo(x + T - 0.7, y + T); }
        c.stroke();
        continue;
      }
'''

BALLOON_HELD = r'''    if (s.powers.balloon && (theme().confetti || p.float)) {
      // the balloon, shrinking as its puff runs out
      const k = 0.55 + 0.45 * Math.max(0, p.air) / PH.FLOAT_T, bx = p.x + p.w / 2 - p.face * 3, by = p.y - 11 - (p.float ? 2 : 0) + (REDUCED ? 0 : Math.sin(frame * 0.08) * 0.8);
      c.save(); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath(); c.moveTo(p.x + p.w / 2, p.y + 4); c.quadraticCurveTo(bx + 2, by + 9, bx, by + 6.5 * k); c.stroke();
      c.fillStyle = '#e2554b'; c.beginPath(); c.ellipse(bx, by, 5 * k, 6.5 * k, 0, 0, 7); c.fill(); c.lineWidth = 0.8; c.stroke();
      c.beginPath(); c.moveTo(bx - 1.2, by + 6.5 * k + 1.4); c.lineTo(bx, by + 6.5 * k); c.lineTo(bx + 1.2, by + 6.5 * k + 1.4); c.closePath(); c.fill();
      c.fillStyle = 'rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(bx - 1.6 * k, by - 2.4 * k, 1.2 * k, 2 * k, -0.4, 0, 7); c.fill();
      c.restore();
    }
'''

BALLOON_ICON = r'''    } else if (pw === 'balloon') {
      // a red party balloon on a string
      c.fillStyle = '#e2554b'; c.beginPath(); c.ellipse(7, 5.6, 4.6, 5.4, 0, 0, 7); c.fill(); c.stroke();
      c.beginPath(); c.moveTo(6, 12); c.lineTo(7, 11); c.lineTo(8, 12); c.closePath(); c.fill(); c.stroke();
      c.lineWidth = 0.7; c.beginPath(); c.moveTo(7, 12); c.quadraticCurveTo(5, 13, 7.5, 14); c.stroke();
      c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(5.4, 3.6, 1.1, 1.8, -0.4, 0, 7); c.fill();
'''

patch(G, [
    ("    { solid: '#e9eff6', spikes: 'holly', enemy: 'snow', mapBg: '#f3f7fb', snowfall: true, snowcap: true },\n",
     "    { solid: '#e9eff6', spikes: 'holly', enemy: 'snow', mapBg: '#f3f7fb', snowfall: true, snowcap: true },\n"
     "    { solid: '#f1c9d6', spikes: 'candles', enemy: 'party', mapBg: '#fff4f7', gloss: 'party', confetti: true },\n"),
    ("  const SNOW = [", "  const PARTY = ['partyhall', 'presents', 'cake', 'games', 'balloons', 'pinata', 'streamers', 'curtains', 'lights', 'ceiling'];\n  const SNOW = ["),
    ("[3, 8, 0, 6, 11, 1, 9, 4, 10, 2, 7, 5]]; // scrap id", "[3, 8, 0, 6, 11, 1, 9, 4, 10, 2, 7, 5], [9, 4, 11, 1, 7, 2, 10, 5, 0, 8, 3, 6]]; // scrap id"),
    ("buildPieces(1010)];", "buildPieces(1010), buildPieces(1111)];"),
    ("paintPicture9, paintPicture10];", "paintPicture9, paintPicture10, paintPicture11];"),
    ("  const PAINTERS = [", PICTURE11 + "  const PAINTERS = ["),
    ("    // world 10: snow day\n",
     "    // world 11: birthday party\n"
     "    partyhall: [['note', 1.5, 1.9, 'a birthday party! 12 more scraps'], ['note', 1.5, 2.85, 'and cake!'], ['gift', 11, 9.35]],\n"
     "    presents: [['note', 8, 1.2, 'so many presents!']],\n"
     "    cake: [['note', 10, 1.2, 'happy birthday!']],\n"
     "    games: [['note', 9, 1.2, 'pin the tail on the donkey'], ['note', 9.6, 7.2, 'careful, hot candles!']],\n"
     "    balloons: [['note', 12.6, 1.9, 'a balloon!']],\n"
     "    pinata: [['note', 12.6, 4.9, 'too tall and too shiny'], ['note', 12.6, 5.85, 'to climb'], ['pinata', 16, 7.2]],\n"
     "    streamers: [['note', 7, 1.2, 'streamers everywhere']],\n"
     "    curtains: [['note', 6.5, 1.2, 'the tall window'], ['note', 1.5, 18.9, 'way up there...']],\n"
     "    lights: [['note', 6.6, 7.2, 'float up to the lights']],\n"
     "    ceiling: [['note', 8, 1.2, 'up by the ceiling!'], ['note', 22.4, 8.2, 'balloons always end up here']],\n"
     "    // world 10: snow day\n"),
    ("glacier: '#cfdfef' }[st]",
     "glacier: '#cfdfef', partyhall: '#fff3f6', presents: '#fff6ea', cake: '#fdf2ff', games: '#f2f8ff', balloons: '#fff8e6', pinata: '#f4fff0', streamers: '#fff0f8', curtains: '#eef4ff', lights: '#2c2a4a', ceiling: '#f6f0ff' }[st]"),
    ("    } else if (SNOW.includes(st)) {\n", PARTY_PAPER + "    } else if (SNOW.includes(st)) {\n"),
    ("['lamp', 'glitter', 'archive', 'dome', 'vault', 'rocket', 'drain', 'pipes', ...NIGHT]", "['lamp', 'glitter', 'archive', 'dome', 'vault', 'rocket', 'drain', 'pipes', 'lights', ...NIGHT]"),
    ("      } else if (d[0] === 'snowman') {\n", PARTY_DECOR + "      } else if (d[0] === 'snowman') {\n"),
    ("      if (theme().spikes === 'holly') {\n", CANDLES + "      if (theme().spikes === 'holly') {\n"),
    ("      if (theme().gloss === 'toy') {\n", PARTY_GLOSS + "      if (theme().gloss === 'toy') {\n"),
    ("  function drawSnow(c, camX, camY, VW, VH, frame) {\n", PARTY_FUNCS + "  function drawSnow(c, camX, camY, VW, VH, frame) {\n"),
    ("    if (theme().enemy === 'snow') { drawSnowEnemy(c, e, frame); return; }\n",
     "    if (theme().enemy === 'snow') { drawSnowEnemy(c, e, frame); return; }\n    if (theme().enemy === 'party') { drawPartyEnemy(c, e, frame); return; }\n"),
    ("    if (theme().snowfall && !REDUCED) drawSnow(c, camX, camY, VW, VH, frame);\n",
     "    if (theme().snowfall && !REDUCED) drawSnow(c, camX, camY, VW, VH, frame);\n    if (theme().confetti && !REDUCED) drawConfetti(c, camX, camY, VW, VH, frame);\n"),
    ("    if (s.powers.flashlight && theme().dark && !p.swim) {\n", BALLOON_HELD + "    if (s.powers.flashlight && theme().dark && !p.swim) {\n"),
    ("    } else if (pw === 'mittens') {\n", BALLOON_ICON + "    } else if (pw === 'mittens') {\n"),
    ("    mittens: { name: 'Mittens',",
     "    balloon: { name: 'The Balloon', how: 'A big red party balloon! While you are in the air, hold jump and the balloon carries you straight up. It only has so much puff, so watch it shrink as you rise. Land on solid ground and it fills right back up. Let go to drop, or keep holding after it runs out to glide.', kb: 'Jump, then keep holding Space to float up.', touch: 'Jump, then keep holding Jump to float up.' },\n    mittens: { name: 'Mittens',"),
    ("    if (here('snorkel')) items.push(['Space / ↓', 'in water: swim', P.snorkel]);\n",
     "    if (here('snorkel')) items.push(['Space / ↓', 'in water: swim', P.snorkel]);\n    if (here('balloon')) items.push(['Hold Space', 'in midair: float up', P.balloon]);\n"),
    ("      ...(toolSeen('mittens') ? [[P.mittens,",
     "      ...(toolSeen('balloon') ? [[P.balloon, 'Float up', t ? 'jump, then keep holding Jump' : 'jump, then keep holding Space']] : []),\n      ...(toolSeen('mittens') ? [[P.mittens,"),
    ("glacier: 'snowday' };",
     "glacier: 'snowday',\n    partyhall: 'party', presents: 'party', cake: 'party', games: 'party', balloons: 'party', pinata: 'party', streamers: 'party', curtains: 'breeze', lights: 'breeze', ceiling: 'breeze' };"),
    ("      dive() {", "      float() { tone(380, 900, 0.28, 'sine', 0.05); noise(0.2, 0.05, 1800, 1, 2600); },\n      deflate() { tone(720, 170, 0.36, 'sawtooth', 0.03); },\n      dive() {"),
    ("      case 'dive':", "      case 'float': SFX.play('float'); break;\n      case 'deflate': SFX.play('deflate'); burst(cx, p.y - 10, 6, { cols: ['#e2554b', '#ffffff'], kind: 'spark', size: 1.4, sp: 0.8, g: 0, life: 16 }); break;\n      case 'dive':"),
])

patch(M, [
    ("  snowday: {",
     "  party: {\n"
     "    title: 'Party Time', bpm: 132, div: 2, barLen: 8, swing: 0.12,\n"
     "    chords: 'C F G C Am F G G C F G Em Am Dm G C',\n"
     "    lead: { inst: 'pluck', vol: 0.33, notes: `\n"
     "      E5 . G5 . C6 . G5 . | A5 . F5 . C5 - - . | B4 . D5 . G5 . B5 . | C6 - - . G5 . E5 . |\n"
     "      A5 . C6 . E6 . C6 . | A5 . F5 . A5 - - . | G5 . B5 . D6 . B5 . | G5 - - . F5 . D5 . |\n"
     "      E5 . G5 . C6 . E6 . | F6 . C6 . A5 . F5 . | D5 . G5 . B5 . D6 . | E6 - - . B5 . G5 . |\n"
     "      A5 . E5 . C5 . E5 . | F5 . A5 . D6 . F5 . | G5 - B5 - D6 - F6 . | E6 . C6 . G5 . C6 . ` },\n"
     "    bass: { inst: 'bass', vol: 0.24, bar: 'R . O . F . O .' },\n"
     "    comp: { inst: 'chk', vol: 0.08, bar: '. X . X . X . X' },\n"
     "    drums: { div: 4, vol: 0.85, seq: 'A A A B A A A F A A A B A A A F', pats: {\n"
     "      A: 'k.h.t.h.k.h.t.h.', B: 'k.h.t.hhk.k.t.h.', F: 'k.h.t.h.k.t.rrrr' } },\n"
     "  },\n"
     "  snowday: {"),
])
print('ok')
