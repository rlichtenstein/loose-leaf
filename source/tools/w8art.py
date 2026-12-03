"""World 8: Bath Time art, sound and UI.  Run once after w8.py."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
M = ROOT + '/src/music.js'

PICTURE8 = r'''  function paintPicture8(c) {
    // bathroom wall tiles over a checkered floor
    c.fillStyle = '#dff1f5'; c.fillRect(0, 0, PIC.W, PIC.H);
    c.strokeStyle = 'rgba(110,160,180,.35)'; c.lineWidth = 0.8;
    for (let x = 0; x <= 240; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 118); c.stroke(); }
    for (let y = 0; y <= 118; y += 16) { c.beginPath(); c.moveTo(0, y); c.lineTo(240, y); c.stroke(); }
    for (let y = 118, row = 0; y < 150; y += 8, row++) for (let x = (row % 2) * 8; x < 240; x += 16) { c.fillStyle = '#bfe0ea'; c.fillRect(x, y, 8, 8); }
    c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.beginPath(); c.moveTo(0, 118); c.lineTo(240, 118); c.stroke();
    // a pink towel on its rack
    c.strokeStyle = '#8a909c'; c.lineWidth = 2; c.beginPath(); c.moveTo(10, 20); c.lineTo(70, 20); c.stroke();
    c.fillStyle = '#f28fa6'; c.fillRect(18, 20, 40, 46); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.strokeRect(18, 20, 40, 46);
    c.fillStyle = '#ffffff'; c.fillRect(18, 54, 40, 3); c.fillRect(18, 59, 40, 1.6);
    // a shelf of shampoo bottles
    c.fillStyle = '#c9ced8'; c.fillRect(166, 44, 64, 4); c.strokeRect(166, 44, 64, 4);
    for (const [bx, bw, bh, col] of [[172, 8, 15, '#4bb36a'], [184, 9, 20, '#3f7be0'], [198, 7, 12, '#f2c230'], [210, 9, 17, '#9b6ef0']]) {
      c.fillStyle = col; c.fillRect(bx, 44 - bh, bw, bh); c.strokeRect(bx, 44 - bh, bw, bh);
      c.fillStyle = '#ffffff'; c.fillRect(bx + bw / 2 - 1.6, 44 - bh - 3, 3.2, 3); c.strokeRect(bx + bw / 2 - 1.6, 44 - bh - 3, 3.2, 3);
    }
    // the doodle, peeking out of the bubbles with a snorkel on
    c.fillStyle = COL.hilite; c.fillRect(100, 70, 13, 15); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(100.6, 70.6, 11.8, 13.8);
    c.fillStyle = 'rgba(170,225,255,.85)'; rrect(c, 103, 72.4, 9, 5, 2); c.fill(); c.lineWidth = 0.8; c.stroke();
    c.fillStyle = COL.graphite; c.fillRect(105.4, 74, 1.4, 1.8); c.fillRect(108.8, 74, 1.4, 1.8);
    c.lineCap = 'round'; c.strokeStyle = COL.graphite; c.lineWidth = 3; c.beginPath(); c.moveTo(101.5, 76); c.lineTo(101.5, 60); c.stroke();
    c.strokeStyle = '#ff8c2e'; c.lineWidth = 1.8; c.stroke(); c.lineCap = 'butt';
    // the tub
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(24, 90); c.lineTo(216, 90); c.quadraticCurveTo(214, 126, 186, 128); c.lineTo(54, 128); c.quadraticCurveTo(26, 126, 24, 90); c.closePath(); c.fill();
    c.fillStyle = 'rgba(120,170,190,.2)'; c.beginPath(); c.moveTo(30, 108); c.quadraticCurveTo(120, 118, 210, 108); c.quadraticCurveTo(208, 126, 186, 127); c.lineTo(54, 127); c.quadraticCurveTo(32, 126, 30, 108); c.closePath(); c.fill();
    c.strokeStyle = COL.graphite; c.lineWidth = 1.3; c.beginPath(); c.moveTo(24, 90); c.lineTo(216, 90); c.quadraticCurveTo(214, 126, 186, 128); c.lineTo(54, 128); c.quadraticCurveTo(26, 126, 24, 90); c.closePath(); c.stroke();
    for (const fx of [60, 180]) { c.fillStyle = '#d9b44a'; c.beginPath(); c.moveTo(fx - 6, 127); c.quadraticCurveTo(fx - 2, 140, fx + 1, 140); c.quadraticCurveTo(fx + 4, 136, fx + 6, 127); c.closePath(); c.fill(); c.lineWidth = 1; c.stroke(); }
    // the faucet
    c.fillStyle = '#c9ced8'; c.fillRect(196, 70, 6, 18); c.strokeRect(196, 70, 6, 18);
    c.beginPath(); c.moveTo(196, 72); c.quadraticCurveTo(184, 70, 184, 80); c.lineTo(188, 80); c.quadraticCurveTo(188, 75, 196, 77); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#6fb6e6'; c.fillRect(185, 81, 2, 7);
    // a mountain of bubbles along the rim
    const sr = mulberry(808);
    for (let i = 0; i < 34; i++) {
      const bx = 30 + sr() * 168, by = 80 + sr() * 9, br = 3.5 + sr() * 5.5;
      c.fillStyle = '#ffffff'; c.beginPath(); c.arc(bx, by, br, 0, 7); c.fill();
      c.strokeStyle = 'rgba(110,160,190,.55)'; c.lineWidth = 0.8; c.stroke();
    }
    c.fillStyle = '#f4f7f8'; rrect(c, 20, 87, 200, 6, 3); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.stroke();
    // a rubber duck riding the foam
    c.fillStyle = '#ffd23f'; c.strokeStyle = COL.graphite; c.lineWidth = 1;
    c.beginPath(); c.ellipse(158, 78, 10, 6.5, 0, 0, 7); c.fill(); c.stroke();
    c.beginPath(); c.arc(165, 68, 5.4, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#ff8c2e'; c.beginPath(); c.moveTo(169.5, 67.5); c.lineTo(175, 69.2); c.lineTo(169.5, 71); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = COL.graphite; c.beginPath(); c.arc(166.4, 66.6, 1, 0, 7); c.fill();
    c.strokeStyle = '#d9a91f'; c.beginPath(); c.moveTo(150, 77); c.quadraticCurveTo(156, 73, 161, 78); c.stroke();
    // bubbles floating up
    for (let i = 0; i < 12; i++) {
      const bx = 40 + sr() * 170, by = 8 + sr() * 62, br = 1.5 + sr() * 4;
      c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.arc(bx, by, br, 0, 7); c.fill();
      c.strokeStyle = 'rgba(100,150,190,.7)'; c.lineWidth = 0.8; c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.95)'; c.beginPath(); c.arc(bx, by, br * 0.62, 3.6, 4.6); c.stroke();
    }
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

BATH_PAPER = r'''    } else if (BATH.includes(st)) {
      if (st === 'drain' || st === 'pipes') {
        // dark pipework: faint pipe runs with joints, and a few old bubbles
        c.strokeStyle = 'rgba(150,180,200,.10)'; c.lineWidth = 10;
        for (let k = 0; k < 3; k++) { const yy = y + 30 + k * 60; c.beginPath(); c.moveTo(x, yy); c.lineTo(x + w, yy); c.stroke(); }
        c.strokeStyle = 'rgba(150,180,200,.16)'; c.lineWidth = 2;
        for (let k = 0; k < 3; k++) for (let gx = x + 40; gx < x + w; gx += 90) c.strokeRect(gx, y + 23 + k * 60, 8, 14);
        c.fillStyle = 'rgba(200,230,255,.08)'; for (let i = 0; i < 18; i++) { c.beginPath(); c.arc(x + rr() * w, y + rr() * h, 1 + rr() * 2.5, 0, 7); c.fill(); }
      } else if (st === 'hamper') {
        // wicker weave, and a few runaway socks
        c.strokeStyle = 'rgba(150,110,60,.16)'; c.lineWidth = 3;
        for (let gy = y + 4, row = 0; gy < y + h; gy += 8, row++) for (let gx = x + (row % 2) * 8; gx < x + w; gx += 16) { c.beginPath(); c.moveTo(gx, gy); c.quadraticCurveTo(gx + 4, gy - 3, gx + 8, gy); c.stroke(); }
        const socks = ['rgba(226,85,75,.2)', 'rgba(63,123,224,.2)', 'rgba(79,191,90,.2)'];
        for (let i = 0; i < 4; i++) { const sx = x + 30 + rr() * (w - 60), sy = y + 30 + rr() * (h - 80); c.fillStyle = socks[i % 3]; c.save(); c.translate(sx, sy); c.rotate(rr() * 6); c.fillRect(-3, -10, 6, 14); c.fillRect(-3, 2, 10, 5); c.restore(); }
      } else if (st === 'towels') {
        // fluffy striped towels hanging in a row
        const tc = ['rgba(242,143,166,.24)', 'rgba(120,190,230,.24)', 'rgba(250,210,110,.28)', 'rgba(150,210,160,.24)'];
        for (let i = 0, tx2 = x + 14; tx2 < x + w - 40; tx2 += 70 + rr() * 20, i++) {
          c.fillStyle = tc[i % 4]; c.fillRect(tx2, y + 18, 44, 70);
          c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(tx2, y + 70, 44, 4); c.fillRect(tx2, y + 78, 44, 2);
        }
        c.strokeStyle = 'rgba(140,150,165,.45)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y + 18); c.lineTo(x + w, y + 18); c.stroke();
      } else if (st === 'medicine') {
        // a mirrored cabinet: glass shelves, bottles and a shine
        c.strokeStyle = 'rgba(140,160,175,.32)'; c.lineWidth = 1.2;
        for (const yy of [y + 48, y + 112]) { c.beginPath(); c.moveTo(x, yy); c.lineTo(x + w, yy); c.stroke(); }
        c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 6;
        for (const gx of [x + 60, x + 210]) { c.beginPath(); c.moveTo(gx, y + h); c.lineTo(gx + 60, y); c.stroke(); }
        const bc = ['rgba(226,85,75,.22)', 'rgba(63,123,224,.22)', 'rgba(242,194,48,.28)', 'rgba(155,110,240,.22)'];
        for (let i = 0; i < 7; i++) { const bx = x + 20 + rr() * (w - 40), bh = 12 + rr() * 14, base = rr() < 0.5 ? y + 48 : y + 112; c.fillStyle = bc[i % 4]; c.fillRect(bx, base - bh, 8, bh); c.fillRect(bx + 2, base - bh - 3, 4, 3); }
      } else {
        // bathroom tiles
        c.strokeStyle = 'rgba(110,160,180,.26)'; c.lineWidth = 1;
        for (let gx = x; gx <= x + w; gx += 16) { c.beginPath(); c.moveTo(gx + 0.5, y); c.lineTo(gx + 0.5, y + h); c.stroke(); }
        for (let gy = y; gy <= y + h; gy += 16) { c.beginPath(); c.moveTo(x, gy + 0.5); c.lineTo(x + w, gy + 0.5); c.stroke(); }
        c.fillStyle = 'rgba(255,255,255,.5)'; for (let i = 0; i < w * h / 1400; i++) { const gx = x + Math.floor(rr() * w / 16) * 16, gy = y + Math.floor(rr() * h / 16) * 16; c.fillRect(gx + 2, gy + 2, 5, 1.2); }
        if (st === 'window' || st === 'shower') {
          // steam and drips
          const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,.1)'); c.fillStyle = g; c.fillRect(x, y, w, h);
          c.strokeStyle = 'rgba(120,170,200,.3)'; c.lineWidth = 1;
          for (let i = 0; i < 14; i++) { const dx = x + rr() * w, dy = y + rr() * h * 0.6, dl = 6 + rr() * 18; c.beginPath(); c.moveTo(dx, dy); c.lineTo(dx, dy + dl); c.stroke(); c.beginPath(); c.arc(dx, dy + dl + 1, 1.3, 0, 7); c.stroke(); }
        }
        if (st === 'window') { c.strokeStyle = 'rgba(150,120,90,.35)'; c.lineWidth = 4; c.strokeRect(x + 40, y + 20, w - 80, 110); c.beginPath(); c.moveTo(x + w / 2, y + 20); c.lineTo(x + w / 2, y + 130); c.moveTo(x + 40, y + 75); c.lineTo(x + w - 40, y + 75); c.stroke(); }
        if (st === 'bathmat') { c.fillStyle = 'rgba(242,143,166,.4)'; rrect(c, x + 16, y + h - 37, 110, 5, 2.5); c.fill(); c.fillStyle = 'rgba(255,255,255,.55)'; for (let gx = x + 20; gx < x + 124; gx += 6) c.fillRect(gx, y + h - 34, 2, 2); }
        if (st === 'tub') { const g = c.createLinearGradient(0, y + 150, 0, y + h); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(255,255,255,.5)'); c.fillStyle = g; c.fillRect(x, y + 150, w, h - 150); }
      }
'''

BATH_DECOR = r'''      } else if (d[0] === 'duck') {
        // a rubber duck
        c.fillStyle = 'rgba(255,210,63,.85)'; c.strokeStyle = 'rgba(46,45,53,.5)'; c.lineWidth = 0.8;
        c.beginPath(); c.ellipse(x, y + 3, 7, 4.5, 0, 0, 7); c.fill(); c.stroke();
        c.beginPath(); c.arc(x + 4, y - 3, 3.6, 0, 7); c.fill(); c.stroke();
        c.fillStyle = 'rgba(255,140,46,.95)'; c.beginPath(); c.moveTo(x + 7, y - 3.4); c.lineTo(x + 10.5, y - 2.4); c.lineTo(x + 7, y - 1.4); c.closePath(); c.fill();
        c.fillStyle = 'rgba(46,45,53,.8)'; c.beginPath(); c.arc(x + 5, y - 4, 0.8, 0, 7); c.fill();
      } else if (d[0] === 'bubbles') {
        const dark = r.paper === 'drain' || r.paper === 'pipes';
        c.strokeStyle = dark ? 'rgba(200,230,255,.35)' : 'rgba(120,170,205,.55)'; c.lineWidth = 0.8;
        for (let i = 0; i < 6; i++) { const bx = x + rr() * 24, by = y + rr() * 18, br = 1.5 + rr() * 3.5; c.beginPath(); c.arc(bx, by, br, 0, 7); c.stroke(); c.beginPath(); c.arc(bx - br * 0.35, by - br * 0.35, br * 0.3, 0, 7); c.stroke(); }
      } else if (d[0] === 'smiley') {
        // drawn with a finger on the steamy glass
        c.strokeStyle = 'rgba(120,150,175,.55)'; c.lineWidth = 1.6;
        c.beginPath(); c.arc(x, y, 11, 0, 7); c.stroke();
        c.beginPath(); c.arc(x, y + 1, 6.5, 0.2 * Math.PI, 0.8 * Math.PI); c.stroke();
        c.fillStyle = 'rgba(120,150,175,.55)'; c.beginPath(); c.arc(x - 4, y - 3, 1.4, 0, 7); c.arc(x + 4, y - 3, 1.4, 0, 7); c.fill();
'''

BATH_ENEMY = r'''  function drawBathEnemy(c, e, frame) {
    const f = e.type === 'crawl' ? (e.vx > 0 ? 1 : -1) : (Math.sin(e.t * 0.05) > 0 ? 1 : -1);
    if (e.type === 'crawl') {
      // a wind-up bath crab: red shell, waving claws, scuttling legs, filling its 12x8 box
      const cx = e.x + e.w / 2, by = e.y + e.h, leg = Math.sin(frame * 0.5) * 0.8, wave = Math.sin(frame * 0.2) * 0.8;
      c.strokeStyle = '#a8322a'; c.lineWidth = 0.8; c.beginPath();
      for (const sd of [-1, 1]) for (let i = 0; i < 2; i++) { c.moveTo(cx + sd * (1.5 + i * 1.6), by - 2.6); c.lineTo(cx + sd * (3.4 + i * 1.6) + leg * (i ? 1 : -1), by - 0.3); }
      c.stroke();
      c.fillStyle = '#e2554b'; c.beginPath(); c.ellipse(cx, by - 3.4, 4.2, 2.8, 0, 0, 7); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
      for (const sd of [-1, 1]) { const kx = cx + sd * 4.6, ky = by - 5.4 + (sd === f ? wave : -wave); c.beginPath(); c.arc(kx, ky, 1.5, 0, 7); c.fill(); c.stroke(); }
      c.lineWidth = 0.6; c.beginPath(); c.moveTo(cx - 1.4, by - 6); c.lineTo(cx - 1.4, by - 7.2); c.moveTo(cx + 1.4, by - 6); c.lineTo(cx + 1.4, by - 7.2); c.stroke();
      c.fillStyle = COL.graphite; c.beginPath(); c.arc(cx - 1.4 + f * 0.3, by - 7.3, 0.7, 0, 7); c.arc(cx + 1.4 + f * 0.3, by - 7.3, 0.7, 0, 7); c.fill();
    } else {
      // a grumpy soap bubble, shimmering, inside its 10x10 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, wob = Math.sin(frame * 0.12) * 0.4, fx = cx + f * 0.6;
      const g = c.createRadialGradient(cx - 1.5, cy - 1.5, 0.5, cx, cy, 5); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(0.6, 'rgba(190,225,255,.5)'); g.addColorStop(1, 'rgba(230,170,255,.6)');
      c.fillStyle = g; c.beginPath(); c.ellipse(cx, cy, 4.8 + wob, 4.8 - wob, 0, 0, 7); c.fill();
      c.strokeStyle = 'rgba(80,110,160,.95)'; c.lineWidth = 0.8; c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.95)'; c.lineWidth = 0.7; c.beginPath(); c.arc(cx, cy, 3.4, 3.6, 4.6); c.stroke();
      c.fillStyle = COL.graphite; c.fillRect(fx - 1.8, cy - 0.6, 1, 1.2); c.fillRect(fx + 0.8, cy - 0.6, 1, 1.2);
      c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath();
      c.moveTo(fx - 2.2, cy - 1.7); c.lineTo(fx - 0.8, cy - 1.1); c.moveTo(fx + 2.2, cy - 1.7); c.lineTo(fx + 0.8, cy - 1.1);
      c.moveTo(fx - 1, cy + 2); c.quadraticCurveTo(fx, cy + 1.3, fx + 1, cy + 2); c.stroke();
    }
  }
'''

WATER = r'''  function drawWater(c, view, frame) {
    if (world.hasWater === undefined) world.hasWater = world.tiles.indexOf(TL.WATER) >= 0;
    if (!world.hasWater) return;
    const path = new Path2D(), tops = [], bub = [];
    for (let ty = view.ty0; ty <= view.ty1; ty++) for (let tx = view.tx0; tx <= view.tx1; tx++) {
      if (tileAt(s, tx, ty) !== TL.WATER) continue;
      path.rect(tx * T, ty * T, T, T);
      const up = tileAt(s, tx, ty - 1);
      if (up !== TL.WATER && up !== TL.SOLID) tops.push(tx, ty);
      const h = ((tx * 73856093) ^ (ty * 19349663)) >>> 0;
      if (h % 9 === 0) bub.push(tx, ty, h);
    }
    // the water sits over everything in it, so whatever is underwater looks submerged
    c.fillStyle = s.powers.snorkel ? 'rgba(64,146,214,.30)' : 'rgba(64,146,214,.40)'; c.fill(path);
    if (!REDUCED && bub.length) {
      c.save(); c.clip(path); c.strokeStyle = 'rgba(235,248,255,.8)'; c.lineWidth = 0.7;
      for (let i = 0; i < bub.length; i += 3) {
        const tx = bub[i], ty = bub[i + 1], h = bub[i + 2], ph = (h >> 4) % 997;
        const yy = ty * T + T - ((frame * 0.35 + ph) % (T * 2)), xx = tx * T + 3 + (h >> 8) % 10 + Math.sin(frame * 0.06 + ph) * 1.2;
        c.beginPath(); c.arc(xx, yy, 0.9 + ((h >> 12) % 2) * 0.5, 0, 7); c.stroke();
      }
      c.restore();
    }
    // the surface: a light band with a little wave
    for (let i = 0; i < tops.length; i += 2) {
      const x = tops[i] * T, y = tops[i + 1] * T;
      c.fillStyle = 'rgba(190,230,250,.6)'; c.fillRect(x, y, T, 2.6);
      c.strokeStyle = 'rgba(255,255,255,.95)'; c.lineWidth = 0.9; c.beginPath();
      for (let k = 0; k <= 4; k++) { const wx = x + k * 4, wy = y + 0.8 + (REDUCED ? 0 : Math.sin(wx * 0.3 + frame * 0.09) * 0.7); k ? c.lineTo(wx, wy) : c.moveTo(wx, wy); }
      c.stroke();
    }
  }
'''

MASK = r'''    if (p.swim) {
      // a diving mask over the eyes and a snorkel up the back of the head
      const ex2 = f > 0 ? p.x + 5.4 : p.x + 2.8, bx = f > 0 ? p.x + 1.6 : p.x + p.w - 1.6;
      c.save(); c.lineCap = 'round';
      c.strokeStyle = COL.graphite; c.lineWidth = 2.6; c.beginPath(); c.moveTo(bx, p.y + 6); c.lineTo(bx, p.y - 3.5); c.stroke();
      c.strokeStyle = '#ff8c2e'; c.lineWidth = 1.4; c.stroke();
      c.strokeStyle = '#3f7be0'; c.lineWidth = 1; c.beginPath(); c.moveTo(bx, p.y + 4.2); c.lineTo(ex2 - 1.4, p.y + 4.2); c.stroke();
      rrect(c, ex2 - 1.6, p.y + 2, 6.8, 4.4, 1.6); c.fillStyle = 'rgba(170,225,255,.6)'; c.fill(); c.strokeStyle = '#2a529c'; c.lineWidth = 0.9; c.stroke();
      c.restore();
    }
'''

SNORKEL_ICON = r'''    } else if (pw === 'snorkel') {
      // a blue diving mask with an orange snorkel
      c.fillStyle = '#3f7be0'; rrect(c, 0.8, 3.6, 10.4, 6.6, 2.6); c.fill(); c.stroke();
      c.fillStyle = 'rgba(200,238,255,.98)'; rrect(c, 2, 4.8, 3.7, 4.2, 1.4); c.fill(); c.stroke(); rrect(c, 6.3, 4.8, 3.7, 4.2, 1.4); c.fill(); c.stroke();
      c.strokeStyle = COL.graphite; c.lineWidth = 2.6; c.beginPath(); c.moveTo(12.3, 0.8); c.lineTo(12.3, 10.4); c.quadraticCurveTo(12.3, 13.2, 9.4, 13.2); c.lineTo(7.4, 13.2); c.stroke();
      c.strokeStyle = '#ff8c2e'; c.lineWidth = 1.3; c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 0.6; c.beginPath(); c.moveTo(2.8, 5.8); c.lineTo(4, 5.4); c.moveTo(7.1, 5.8); c.lineTo(8.3, 5.4); c.stroke();
'''

URCHINS = r'''      if (theme().spikes === 'urchins') {
        // spiky bath-toy sea urchins
        const cx = x + 8, cy = y + 11.5;
        c.strokeStyle = '#5a2e78'; c.lineWidth = 1; c.beginPath();
        for (let i = 0; i < 9; i++) { const a = Math.PI + i * Math.PI / 8; c.moveTo(cx + Math.cos(a) * 3, cy + Math.sin(a) * 3); c.lineTo(cx + Math.cos(a) * 7.2, cy + Math.sin(a) * 7.2); }
        c.stroke();
        c.fillStyle = '#9b6ef0'; c.beginPath(); c.arc(cx, cy + 1, 4.4, Math.PI, 0); c.lineTo(cx + 4.4, y + T); c.lineTo(cx - 4.4, y + T); c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
        continue;
      }
'''

patch(G, [
    # look of the world
    ("    { solid: '#6f7c9c', spikes: 'thorns', enemy: 'night', mapBg: '#e6eaf4', fireflies: true },\n",
     "    { solid: '#6f7c9c', spikes: 'thorns', enemy: 'night', mapBg: '#e6eaf4', fireflies: true },\n"
     "    { solid: '#b7d6e0', spikes: 'urchins', enemy: 'bath', mapBg: '#eef7fa' },\n"),
    ("  const NIGHT = ['porch',",
     "  const BATH = ['bathmat', 'basin', 'medicine', 'towels', 'window', 'shower', 'tub', 'drain', 'pipes', 'hamper'];\n  const NIGHT = ['porch',"),
    # the drawing
    ("[10, 3, 7, 0, 5, 11, 1, 8, 4, 9, 2, 6]]; // scrap id", "[10, 3, 7, 0, 5, 11, 1, 8, 4, 9, 2, 6], [4, 9, 1, 11, 6, 2, 8, 0, 10, 5, 3, 7]]; // scrap id"),
    ("buildPieces(7777)];", "buildPieces(7777), buildPieces(8808)];"),
    ("  const PAINTERS = [paintPicture, paintPicture2, paintPicture3, paintPicture4, paintPicture5, paintPicture6, paintPicture7];",
     PICTURE8 + "  const PAINTERS = [paintPicture, paintPicture2, paintPicture3, paintPicture4, paintPicture5, paintPicture6, paintPicture7, paintPicture8];"),
    # notes on the walls
    ("    // world 7: the backyard at night\n",
     "    // world 8: bath time\n"
     "    bathmat: [['note', 1.5, 1.9, 'bath time! 12 more scraps'], ['note', 1.5, 2.85, 'and somebody left the tap running'], ['duck', 6.5, 9.4]],\n"
     "    basin: [['note', 10, 1.9, 'the sink is full to the brim'], ['note', 10, 2.85, 'too deep to dive in... for now']],\n"
     "    medicine: [['note', 1.5, 1.9, 'the medicine cabinet'], ['note', 1.5, 7.9, 'brush your teeth!'], ['bubbles', 9, 7.6]],\n"
     "    towels: [['note', 2, 1.9, 'warm fluffy towels'], ['duck', 30, 9.4]],\n"
     "    window: [['note', 10, 1.9, 'a steamy window'], ['smiley', 15, 3.4]],\n"
     "    shower: [['note', 1.4, 0.95, 'drip, drip, drip']],\n"
     "    tub: [['note', 1.5, 1.9, 'the bathtub!'], ['note', 1.5, 2.85, 'dive in and look around'], ['duck', 12, 9.4], ['bubbles', 4, 8]],\n"
     "    drain: [['note', 1.4, 0.95, 'down the drain'], ['bubbles', 12, 8.2]],\n"
     "    pipes: [['note', 1.2, 1.95, 'under the sink'], ['bubbles', 7.5, 8.2]],\n"
     "    hamper: [['note', 1.5, 1.9, 'the laundry hamper'], ['note', 1.5, 2.85, 'phew! socks everywhere']],\n"
     "    // world 7: the backyard at night\n"),
    ("['note', 7, 2.85, 'the last 12 scraps!']", "['note', 7, 2.85, '12 more scraps out here']"),
    # paper
    ("moonhill: '#1c2140' }[st]",
     "moonhill: '#1c2140', bathmat: '#e3f2f6', basin: '#e8f2f5', medicine: '#eef2f2', towels: '#f7eff1', window: '#e6eef4', shower: '#dceef3', tub: '#eaf5f8', drain: '#26323c', pipes: '#2c3640', hamper: '#efe6d6' }[st]"),
    ("    } else if (NIGHT.includes(st)) {\n", BATH_PAPER + "    } else if (NIGHT.includes(st)) {\n"),
    ("['lamp', 'glitter', 'archive', 'dome', 'vault', 'rocket', ...NIGHT]", "['lamp', 'glitter', 'archive', 'dome', 'vault', 'rocket', 'drain', 'pipes', ...NIGHT]"),
    ("      } else if (d[0] === 'lampArm') {\n", BATH_DECOR + "      } else if (d[0] === 'lampArm') {\n"),
    ("      if (theme().spikes === 'tacks') {\n", URCHINS + "      if (theme().spikes === 'tacks') {\n"),
    # enemies and water
    ("  function drawNightEnemy(c, e, frame) {\n", BATH_ENEMY + "  function drawNightEnemy(c, e, frame) {\n"),
    ("    if (theme().enemy === 'night') { drawNightEnemy(c, e, frame); return; }\n",
     "    if (theme().enemy === 'night') { drawNightEnemy(c, e, frame); return; }\n    if (theme().enemy === 'bath') { drawBathEnemy(c, e, frame); return; }\n"),
    ("  function drawEnemy(c, e, frame) {\n", WATER + "  function drawEnemy(c, e, frame) {\n"),
    ("    drawPlayer(c, s, frame);\n", "    drawPlayer(c, s, frame);\n    drawWater(c, view, frame);\n"),
    ("    if (s.powers.umbrella && !p.glide && overlapsCode(", MASK + "    if (s.powers.umbrella && !p.glide && overlapsCode("),
    ("      else if (q.kind === 'ink') {", "      else if (q.kind === 'bubble') { c.strokeStyle = q.col; c.lineWidth = 0.7; c.beginPath(); c.arc(q.x, q.y, q.size, 0, 7); c.stroke(); }\n      else if (q.kind === 'ink') {"),
    ("        else if (code === 14) c.fillStyle = 'rgba(90,120,210,.4)';\n",
     "        else if (code === 14) c.fillStyle = 'rgba(90,120,210,.4)';\n        else if (code === 15) c.fillStyle = 'rgba(64,146,214,.5)';\n"),
    # tool icon and card
    ("    } else if (pw === 'spring') {\n", SNORKEL_ICON + "    } else if (pw === 'spring') {\n"),
    ("    umbrella: { name: 'The Umbrella',",
     "    snorkel: { name: 'The Snorkel', how: 'The water in the bathroom is deep. Without a snorkel you just float on top, as if it were solid ground. With it you can dive right in and swim anywhere underwater. Hold jump to swim up, hold down to dive, and let go to sink slowly. Swim up to the surface and keep holding jump to leap out.', kb: 'In water: hold Space to swim up and ↓ to dive. Keep holding Space at the surface to jump out.', touch: 'In water: hold Jump to swim up and hold ↓ to dive. Keep holding Jump at the surface to jump out.' },\n    umbrella: { name: 'The Umbrella',"),
    ("    if (toolSeen('spring')) items.push(['Space ×3', 'bounce higher', P.spring]);\n",
     "    if (toolSeen('spring')) items.push(['Space ×3', 'bounce higher', P.spring]);\n    if (toolSeen('snorkel')) items.push(['Space / ↓', 'in water: swim', P.snorkel]);\n"),
    ("      ...(toolSeen('umbrella') ? [[P.umbrella,",
     "      ...(toolSeen('snorkel') ? [[P.snorkel, 'Swim', t ? 'in water, hold Jump to swim up and ↓ to dive' : 'in water, hold Space to swim up and ↓ to dive']] : []),\n      ...(toolSeen('umbrella') ? [[P.umbrella,"),
    # sounds and music
    ("jars: 'breeze' };",
     "jars: 'breeze',\n    bathmat: 'bubbles', basin: 'bubbles', medicine: 'bubbles', towels: 'bubbles', window: 'bubbles', shower: 'bubbles', tub: 'bubbles', drain: 'under', pipes: 'under', hamper: 'quiet' };"),
    ("      drip() {", "      dive() { noise(0.24, 0.24, 900, 0.8, 260); tone(620, 230, 0.18, 'sine', 0.06); },\n"
     "      surface() { noise(0.16, 0.2, 380, 0.9, 1700); tone(300, 760, 0.12, 'sine', 0.05); },\n"
     "      bubble() { tone(700 + Math.random() * 500, 1500 + Math.random() * 600, 0.05, 'sine', 0.025); },\n      drip() {"),
    ("      case 'zip': SFX.play('zip'); break;\n",
     "      case 'zip': SFX.play('zip'); break;\n"
     "      case 'dive': SFX.play('dive'); burst(cx, p.y + 2, 10, { cols: ['#ffffff', '#bfe3f7', '#7fc0ea'], kind: 'ink', size: 1.1, sp: 1.4, a0: -Math.PI, spread: Math.PI, g: 0.12, life: 22 }); break;\n"
     "      case 'surface': SFX.play('surface'); burst(cx, fy, 12, { cols: ['#ffffff', '#bfe3f7', '#7fc0ea'], kind: 'ink', size: 1.1, sp: 1.6, a0: -Math.PI, spread: Math.PI, g: 0.12, life: 24 }); break;\n"),
    # swimming in the input loop
    ("magTarget = null, lockedDoor = null, rainHinted = false;", "magTarget = null, lockedDoor = null, rainHinted = false, waterHinted = false;"),
    ("magTarget = null; rainHinted = false; }", "magTarget = null; rainHinted = false; waterHinted = false; }"),
    ("drawReady = !!(s.powers.pencil && p0.pencil && !p0.onGround", "drawReady = !!(s.powers.pencil && p0.pencil && !p0.swim && !p0.onGround"),
    ("const glideReady = !!(!drawReady && s.powers.plane && !p0.onGround", "const glideReady = !!(!drawReady && s.powers.plane && !p0.swim && !p0.onGround"),
    ("    const canDrop = !s.dead && onOneWay(s);", "    const canDrop = !s.dead && (onOneWay(s) || s.p.swim);"),
    ("    // a story door without the card: say so once per visit to that door\n",
     "    // swimming leaves a trail of bubbles; floating on deep water without a snorkel gets explained once\n"
     "    if (s.p.swim && !s.dead && s.frame % 22 === 0) { burst(s.p.x + s.p.w / 2 + s.p.face * 4, s.p.y + 3, 1, { cols: ['rgba(255,255,255,.95)', 'rgba(200,235,255,.95)'], kind: 'bubble', size: 1.2 + Math.random(), sp: 0.2, a0: -Math.PI / 2 - 0.3, spread: 0.6, g: -0.03, life: 50 }); if (Math.random() < 0.3) SFX.play('bubble'); }\n"
     "    if (!s.powers.snorkel && !waterHinted && s.p.onGround && tileAt(s, Math.floor((s.p.x + s.p.w / 2) / T), Math.floor((s.p.y + s.p.h + 1) / T)) === TL.WATER) { waterHinted = true; SFX.play('drip'); toast('The water is too deep to dive into, so you float on top. You need something to breathe with.', 3200); }\n"
     "    // a story door without the card: say so once per visit to that door\n"),
    # what the end of each world promises next
    ("'But the back door is open, and the last scraps have blown out into the yard.'];",
     "'But the back door is open, and more scraps have blown out into the yard.',\n"
     "      'But upstairs the bath is running over, and more scraps are floating in the tub.',\n"
     "      'But a trail of soggy scraps leads up the ladder and into the dark attic.',\n"
     "      'But the attic window looks out on fresh snow, and scraps are blowing across the yard.',\n"
     "      'But back inside a birthday party is starting, and scraps are tangled in the streamers.',\n"
     "      'But one balloon floated off with the last scraps, all the way up into space.'];"),
])

patch(M, [
    ("};\nTRACKS.finale =",
     "  bubbles: {\n"
     "    title: 'Bubble Bath', bpm: 108, div: 2, barLen: 8, swing: 0.08,\n"
     "    chords: 'G Em C D G Em Am D C D Bm Em Am D G D',\n"
     "    lead: { inst: 'pluck', vol: 0.33, notes: `\n"
     "      B4 . D5 G5 B5 . G5 . | E5 . G5 . B5 - - . | C6 . B5 A5 G5 . E5 . | F#5 - - . A5 . D5 . |\n"
     "      G5 . B5 . D6 . B5 . | G5 . E5 . B4 - - . | C5 . E5 . A5 . C6 . | B5 - A5 . F#5 - - . |\n"
     "      E5 . G5 . C6 - B5 . | A5 . F#5 . D5 - - . | D5 . F#5 . B5 . A5 . | G5 - - . E5 . B4 . |\n"
     "      C5 . E5 . A5 . G5 . | F#5 . A5 . D6 - C6 . | B5 - - . G5 . D5 . | F#5 . A5 . C6 . A5 . ` },\n"
     "    bass: { inst: 'bass', vol: 0.22, bar: 'R . F . O . F .' },\n"
     "    arp: { inst: 'box', vol: 0.06, bar: 'O . T . F . T .' },\n"
     "    drums: { div: 4, vol: 0.5, seq: 'A A A A A A A F A A A A A A A F', pats: {\n"
     "      A: 'k...t.h.k.r.t.h.', F: 'k...t.h.k.t.rrrr' } },\n"
     "  },\n"
     "};\nTRACKS.finale ="),
])
print('ok')
