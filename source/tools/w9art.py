"""World 9: The Attic art, sound and UI.  Run once after w9.py."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
M = ROOT + '/src/music.js'

PICTURE9 = r'''  function paintPicture9(c) {
    // the attic at night: plank walls under a sloping roof
    c.fillStyle = '#4a3a30'; c.fillRect(0, 0, PIC.W, PIC.H);
    c.strokeStyle = 'rgba(20,12,8,.35)'; c.lineWidth = 1;
    for (let x = 0; x < 240; x += 18) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 118); c.stroke(); }
    c.fillStyle = '#2e231d';
    c.beginPath(); c.moveTo(0, 0); c.lineTo(84, 0); c.lineTo(0, 70); c.closePath(); c.fill();
    c.beginPath(); c.moveTo(240, 0); c.lineTo(156, 0); c.lineTo(240, 70); c.closePath(); c.fill();
    c.strokeStyle = '#7a5a40'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, 72); c.lineTo(86, 0); c.moveTo(240, 72); c.lineTo(154, 0); c.stroke();
    c.strokeStyle = COL.graphite; c.lineWidth = 1; c.beginPath(); c.moveTo(0, 75.5); c.lineTo(89.5, 0); c.moveTo(240, 75.5); c.lineTo(150.5, 0); c.stroke();
    // the round window with the moon in it
    const sr = mulberry(909);
    c.fillStyle = '#1b2448'; c.beginPath(); c.arc(120, 36, 20, 0, 7); c.fill();
    for (let i = 0; i < 10; i++) { c.fillStyle = 'rgba(255,245,210,.9)'; c.beginPath(); c.arc(106 + sr() * 28, 22 + sr() * 28, 0.6 + sr() * 0.6, 0, 7); c.fill(); }
    c.fillStyle = '#fff3c4'; c.beginPath(); c.arc(128, 29, 6, 0, 7); c.fill();
    c.strokeStyle = '#8a6a48'; c.lineWidth = 4; c.beginPath(); c.arc(120, 36, 20, 0, 7); c.stroke();
    c.lineWidth = 2; c.beginPath(); c.moveTo(100, 36); c.lineTo(140, 36); c.moveTo(120, 16); c.lineTo(120, 56); c.stroke();
    c.strokeStyle = COL.graphite; c.lineWidth = 1; c.beginPath(); c.arc(120, 36, 22, 0, 7); c.stroke();
    const mg = c.createLinearGradient(120, 56, 120, 118); mg.addColorStop(0, 'rgba(200,215,255,.22)'); mg.addColorStop(1, 'rgba(200,215,255,0)');
    c.fillStyle = mg; c.beginPath(); c.moveTo(106, 52); c.lineTo(134, 52); c.lineTo(152, 118); c.lineTo(88, 118); c.closePath(); c.fill();
    // floorboards
    c.fillStyle = '#7a5c42'; c.fillRect(0, 118, 240, 32);
    c.strokeStyle = 'rgba(30,18,10,.4)'; for (let y = 125; y < 150; y += 8) { c.beginPath(); c.moveTo(0, y); c.lineTo(240, y); c.stroke(); }
    c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.beginPath(); c.moveTo(0, 118); c.lineTo(240, 118); c.stroke();
    // a cobweb up in the corner
    c.strokeStyle = 'rgba(235,230,220,.6)'; c.lineWidth = 0.6;
    for (let i = 0; i <= 5; i++) { const a = i / 5 * Math.PI / 2; c.beginPath(); c.moveTo(1, 1); c.lineTo(1 + Math.cos(a) * 30, 1 + Math.sin(a) * 30); c.stroke(); }
    for (const rd of [10, 18, 26]) { c.beginPath(); c.arc(1, 1, rd, 0, Math.PI / 2); c.stroke(); }
    // a stack of cardboard boxes
    const box = (x, y, w, h, col) => { c.fillStyle = col; c.fillRect(x, y, w, h); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.strokeRect(x, y, w, h); c.fillStyle = 'rgba(240,226,170,.75)'; c.fillRect(x + w / 2 - 3, y, 6, h); };
    box(12, 88, 36, 30, '#c9a06a'); box(50, 98, 26, 20, '#b88f5c'); box(20, 64, 28, 24, '#d4ad78');
    c.fillStyle = COL.graphite; c.font = '700 7px Kalam, "Comic Sans MS", cursive'; c.fillText('TOYS', 17, 108);
    // grandpa's old trunk
    c.fillStyle = '#6b3f26'; c.fillRect(150, 98, 50, 20); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.strokeRect(150, 98, 50, 20);
    c.beginPath(); c.moveTo(150, 98); c.quadraticCurveTo(175, 84, 200, 98); c.closePath(); c.fillStyle = '#7d4a2e'; c.fill(); c.stroke();
    c.fillStyle = '#d9b44a'; for (const [bx, by] of [[150, 98], [194, 98], [150, 112], [194, 112]]) { c.fillRect(bx, by, 6, 6); c.strokeRect(bx, by, 6, 6); }
    c.fillRect(172, 96, 6, 7); c.strokeRect(172, 96, 6, 7);
    // a rocking horse
    c.save(); c.translate(220, 100);
    c.strokeStyle = '#8a5a2e'; c.lineWidth = 2.4; c.beginPath(); c.arc(0, -30, 46, Math.PI * 0.37, Math.PI * 0.63); c.stroke();
    c.strokeStyle = COL.graphite; c.lineWidth = 1.4; c.beginPath(); c.moveTo(-8, -2); c.lineTo(-11, 14); c.moveTo(8, -2); c.lineTo(11, 14); c.stroke();
    c.fillStyle = '#f4efe6'; c.lineWidth = 1; c.beginPath(); c.ellipse(0, -4, 13, 6, 0, 0, 7); c.fill(); c.stroke();
    c.beginPath(); c.ellipse(13, -14, 4.5, 7.5, 0.5, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#d64538'; c.fillRect(-5, -10, 9, 4); c.strokeRect(-5, -10, 9, 4);
    c.strokeStyle = '#d64538'; c.lineWidth = 2; c.beginPath(); c.moveTo(8, -20); c.quadraticCurveTo(6, -12, 7, -8); c.stroke();
    c.fillStyle = COL.graphite; c.beginPath(); c.arc(15, -16, 0.9, 0, 7); c.fill();
    c.restore();
    // the doodle and its flashlight, and the beam full of dust
    const bg = c.createLinearGradient(118, 111, 206, 105); bg.addColorStop(0, 'rgba(255,240,160,.6)'); bg.addColorStop(1, 'rgba(255,240,160,.08)');
    c.fillStyle = bg; c.beginPath(); c.moveTo(118, 108); c.lineTo(208, 80); c.lineTo(208, 128); c.lineTo(118, 114); c.closePath(); c.fill();
    for (let i = 0; i < 16; i++) { const t = sr(), dx = 122 + t * 80, dy = 111 + (sr() - 0.5) * (6 + t * 40); c.fillStyle = 'rgba(255,250,220,.9)'; c.fillRect(dx, dy, 1.2, 1.2); }
    c.fillStyle = COL.hilite; c.fillRect(96, 104, 13, 14); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(96.6, 104.6, 11.8, 12.8);
    c.fillStyle = COL.graphite; c.fillRect(102.5, 108, 1.5, 2.2); c.fillRect(105.6, 108, 1.5, 2.2);
    c.lineWidth = 0.9; c.beginPath(); c.arc(104.6, 112, 2, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.fillStyle = '#d64538'; c.fillRect(108, 109, 8, 4); c.strokeRect(108, 109, 8, 4);
    c.fillStyle = '#fff3a0'; c.fillRect(116, 108, 2.5, 6); c.strokeRect(116, 108, 2.5, 6);
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

ATTIC_PAPER = r'''    } else if (ATTIC.includes(st)) {
      if (st === 'chimney') {
        // old sooty bricks
        c.strokeStyle = 'rgba(140,80,60,.28)'; c.lineWidth = 1;
        for (let gy = y, row = 0; gy < y + h; gy += 10, row++) {
          c.beginPath(); c.moveTo(x, gy + 0.5); c.lineTo(x + w, gy + 0.5); c.stroke();
          for (let gx = x + (row % 2) * 12; gx < x + w; gx += 24) { c.beginPath(); c.moveTo(gx + 0.5, gy); c.lineTo(gx + 0.5, gy + 10); c.stroke(); }
        }
        c.fillStyle = 'rgba(40,30,30,.09)'; for (let i = 0; i < 30; i++) { c.beginPath(); c.arc(x + rr() * w, y + rr() * h, 3 + rr() * 8, 0, 7); c.fill(); }
      } else {
        // rough wooden planks with nail heads
        c.strokeStyle = 'rgba(120,85,50,.22)'; c.lineWidth = 1;
        for (let gx = x; gx < x + w; gx += 24) { c.beginPath(); c.moveTo(gx + 0.5, y); c.lineTo(gx + 0.5, y + h); c.stroke(); }
        c.strokeStyle = 'rgba(120,85,50,.11)'; c.lineWidth = 0.8;
        for (let i = 0; i < w * h / 900; i++) { const gx = x + Math.floor(rr() * w / 24) * 24 + 4 + rr() * 16, gy = y + rr() * h; c.beginPath(); c.moveTo(gx, gy); c.lineTo(gx + (rr() - 0.5) * 2, gy + 10 + rr() * 16); c.stroke(); }
        c.fillStyle = 'rgba(80,60,40,.35)'; for (let gx = x + 12; gx < x + w; gx += 24) for (let gy = y + 14; gy < y + h; gy += 64) { c.beginPath(); c.arc(gx, gy, 0.9, 0, 7); c.fill(); }
        if (st === 'rafters' || st === 'hatch') {
          c.strokeStyle = 'rgba(110,75,45,.2)'; c.lineWidth = 10;
          c.beginPath(); c.moveTo(x, y + h * 0.6); c.lineTo(x + w * 0.35, y); c.moveTo(x + w, y + h * 0.6); c.lineTo(x + w * 0.65, y); c.stroke();
        }
        if (st === 'roundwin') {
          const cx = x + w * 0.5, cy = y + 60;
          const g = c.createLinearGradient(0, cy, 0, y + h); g.addColorStop(0, 'rgba(190,205,255,.35)'); g.addColorStop(1, 'rgba(190,205,255,0)');
          c.fillStyle = g; c.beginPath(); c.moveTo(cx - 30, cy); c.lineTo(cx + 30, cy); c.lineTo(cx + 60, y + h); c.lineTo(cx - 60, y + h); c.closePath(); c.fill();
          c.fillStyle = 'rgba(30,40,80,.55)'; c.beginPath(); c.arc(cx, cy, 34, 0, 7); c.fill();
          for (let i = 0; i < 12; i++) { c.fillStyle = 'rgba(255,245,210,.8)'; c.beginPath(); c.arc(cx - 26 + rr() * 52, cy - 26 + rr() * 52, 0.6 + rr() * 0.6, 0, 7); c.fill(); }
          c.fillStyle = 'rgba(255,243,196,.9)'; c.beginPath(); c.arc(cx + 10, cy - 10, 9, 0, 7); c.fill();
          c.strokeStyle = 'rgba(120,85,50,.6)'; c.lineWidth = 5; c.beginPath(); c.arc(cx, cy, 34, 0, 7); c.stroke();
          c.lineWidth = 3; c.beginPath(); c.moveTo(cx - 34, cy); c.lineTo(cx + 34, cy); c.moveTo(cx, cy - 34); c.lineTo(cx, cy + 34); c.stroke();
        }
        if (st === 'boxes') {
          for (let i = 0; i < 6; i++) { const bw = 30 + rr() * 30, bh = 24 + rr() * 24, bx = x + 10 + rr() * (w - bw - 20), by = y + 20 + rr() * (h - bh - 40); c.fillStyle = 'rgba(200,160,100,.2)'; c.fillRect(bx, by, bw, bh); c.fillStyle = 'rgba(240,226,170,.3)'; c.fillRect(bx + bw / 2 - 3, by, 6, bh); }
        }
        if (st === 'wardrobe') {
          c.strokeStyle = 'rgba(110,75,45,.3)'; c.lineWidth = 2;
          c.strokeRect(x + 24, y + 10, w / 2 - 30, h - 44); c.strokeRect(x + w / 2 + 6, y + 10, w / 2 - 30, h - 44);
          c.fillStyle = 'rgba(110,75,45,.4)'; c.beginPath(); c.arc(x + w / 2 - 12, y + h / 2 - 10, 2.4, 0, 7); c.arc(x + w / 2 + 12, y + h / 2 - 10, 2.4, 0, 7); c.fill();
          const cc = ['rgba(90,110,150,.18)', 'rgba(150,90,90,.18)', 'rgba(90,130,90,.18)'];
          for (let i = 0; i < 3; i++) { const hx = x + 50 + i * 90; c.fillStyle = cc[i]; c.beginPath(); c.moveTo(hx, y + 24); c.lineTo(hx + 22, y + 34); c.lineTo(hx + 18, y + 96); c.lineTo(hx - 18, y + 96); c.lineTo(hx - 22, y + 34); c.closePath(); c.fill(); }
        }
        if (st === 'cobwebs') { drawWeb(c, x + 1, y + 1, 46, 0); drawWeb(c, x + w - 1, y + 1, 38, 1); }
        if (st === 'oldlamp') { const lx = x + 9.5 * T, ly = y + 7.3 * T, g = c.createRadialGradient(lx, ly, 4, lx, ly, 110); g.addColorStop(0, 'rgba(255,214,140,.45)'); g.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = g; c.fillRect(x, y, w, h); }
      }
'''

ATTIC_DECOR = r'''      } else if (d[0] === 'web') {
        drawWeb(c, x, y, d[3] || 34, d[4] || 0);
      } else if (d[0] === 'rhorse') {
        // a rocking horse, faint on the wall
        c.save(); c.translate(x, y); c.globalAlpha = 0.55;
        c.strokeStyle = '#8a5a2e'; c.lineWidth = 2.4; c.beginPath(); c.arc(0, -30, 46, Math.PI * 0.37, Math.PI * 0.63); c.stroke();
        c.strokeStyle = 'rgba(46,45,53,.8)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(-8, -2); c.lineTo(-11, 14); c.moveTo(8, -2); c.lineTo(11, 14); c.stroke();
        c.fillStyle = '#f4efe6'; c.lineWidth = 1; c.beginPath(); c.ellipse(0, -4, 13, 6, 0, 0, 7); c.fill(); c.stroke();
        c.beginPath(); c.ellipse(13, -14, 4.5, 7.5, 0.5, 0, 7); c.fill(); c.stroke();
        c.fillStyle = '#d64538'; c.fillRect(-5, -10, 9, 4);
        c.restore();
'''

ATTIC_FUNCS = r'''  function drawWeb(c, x, y, size, dir) {
    // a cobweb fanning out of a corner (dir 1 for a right-hand corner)
    c.save(); c.translate(x, y); c.scale(dir ? -1 : 1, 1);
    c.strokeStyle = 'rgba(100,92,88,.42)'; c.lineWidth = 0.7;
    for (let i = 0; i <= 5; i++) { const a = i / 5 * Math.PI / 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * size, Math.sin(a) * size); c.stroke(); }
    for (const k of [0.3, 0.55, 0.8]) {
      c.beginPath();
      for (let i = 0; i <= 5; i++) {
        const a = i / 5 * Math.PI / 2, rd = size * k, px = Math.cos(a) * rd, py = Math.sin(a) * rd;
        if (!i) c.moveTo(px, py); else { const am = (i - 0.5) / 5 * Math.PI / 2, rm = rd * 0.86; c.quadraticCurveTo(Math.cos(am) * rm, Math.sin(am) * rm, px, py); }
      }
      c.stroke();
    }
    c.restore();
  }
  function drawShadow(c, tx, ty, frame) {
    // a block of solid darkness; your flashlight melts the ones near you
    const x = tx * T, y = ty * T, p = s.p;
    let a = 0.94;
    if (s.powers.flashlight) a = clamp((Math.hypot(x + 8 - (p.x + p.w / 2), y + 8 - (p.y + p.h / 2)) - 26) / 70, 0.08, 0.8);
    c.fillStyle = `rgba(30,22,52,${a})`; c.fillRect(x, y, T, T);
    const r = mulberry(tx * 3571 + ty * 7919), wob = REDUCED ? 0 : Math.sin(frame * 0.05 + tx * 1.3 + ty * 2.1);
    const open = (code) => code !== TL.SHADOW && code !== TL.SOLID;
    c.fillStyle = `rgba(30,22,52,${a * 0.8})`;
    if (open(tileAt(s, tx, ty - 1))) for (const k of [3, 8, 13]) { c.beginPath(); c.arc(x + k + r() * 2, y + 0.5 + wob * 0.6, 2.4 + r() * 1.4, 0, 7); c.fill(); }
    if (open(tileAt(s, tx, ty + 1))) for (const k of [3, 8, 13]) { c.beginPath(); c.arc(x + k + r() * 2, y + T - 0.5 - wob * 0.6, 2.4 + r() * 1.4, 0, 7); c.fill(); }
    if (open(tileAt(s, tx - 1, ty))) for (const k of [4, 11]) { c.beginPath(); c.arc(x + 0.5 - wob * 0.6, y + k + r() * 2, 2.4 + r() * 1.4, 0, 7); c.fill(); }
    if (open(tileAt(s, tx + 1, ty))) for (const k of [4, 11]) { c.beginPath(); c.arc(x + T - 0.5 + wob * 0.6, y + k + r() * 2, 2.4 + r() * 1.4, 0, 7); c.fill(); }
    c.strokeStyle = `rgba(140,115,210,${a * 0.35})`; c.lineWidth = 0.8;
    if (r() < 0.5) { const sx = x + 4 + r() * 8, sy = y + 4 + r() * 8; c.beginPath(); c.arc(sx, sy, 2.5, frame * 0.02, frame * 0.02 + 4); c.stroke(); }
  }
  function drawDust(c, camX, camY, VW, VH, frame) {
    // dust motes drifting through the attic air
    world.rooms.forEach((r, ri) => {
      if (r.px >= camX + VW || r.px + r.pw <= camX || r.py >= camY + VH || r.py + r.ph <= camY) return;
      const rr = mulberry(ri * 613 + 7), n = Math.round(r.pw * r.ph / 4000);
      for (let i = 0; i < n; i++) {
        const bx = r.px + 10 + rr() * (r.pw - 20), by = r.py + 10 + rr() * (r.ph - 20), ph = rr() * 6.28, sp = 0.004 + rr() * 0.006;
        const fx = bx + Math.sin(frame * sp + ph) * 14, fy = by + Math.sin(frame * sp * 0.7 + ph * 2) * 10;
        c.fillStyle = `rgba(255,248,225,${0.4 + 0.3 * Math.sin(frame * 0.03 + ph)})`; c.fillRect(fx - 0.6, fy - 0.6, 1.3, 1.3);
      }
    });
  }
  function drawDark(c, camX, camY, VW, VH) {
    // the attic is dim: a pool of light around the doodle, and a beam once you have the flashlight
    const p = s.p, lit = !!s.powers.flashlight, cx = p.x + p.w / 2, cy = p.y + p.h / 2, fx = cx + (lit ? p.face * 24 : 0);
    const g = c.createRadialGradient(fx, cy, lit ? 36 : 28, fx, cy, lit ? 150 : 108);
    g.addColorStop(0, 'rgba(14,10,30,0)'); g.addColorStop(1, `rgba(14,10,30,${lit ? 0.4 : 0.52})`);
    c.fillStyle = g; c.fillRect(camX - 8, camY - 8, VW + 16, VH + 16);
    if (lit && !s.dead) {
      const bx = cx + p.face * 7, by = p.y + 8, len = 112, sp = 0.4, a0 = p.face > 0 ? 0 : Math.PI;
      const bg = c.createRadialGradient(bx, by, 4, bx, by, len); bg.addColorStop(0, 'rgba(255,240,170,.3)'); bg.addColorStop(1, 'rgba(255,240,170,0)');
      c.fillStyle = bg; c.beginPath(); c.moveTo(bx, by); c.arc(bx, by, len, a0 - sp, a0 + sp); c.closePath(); c.fill();
    }
  }
  function drawAtticEnemy(c, e, frame) {
    const f = e.type === 'crawl' ? (e.vx > 0 ? 1 : -1) : (Math.sin(e.t * 0.05) > 0 ? 1 : -1);
    if (e.type === 'crawl') {
      // a dust bunny: a grey fluffball with big eyes, filling its 12x8 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2 + 0.4, hop = Math.abs(Math.sin(frame * 0.25)) * 0.7;
      c.fillStyle = '#aaa49c'; c.beginPath();
      for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, rd = i % 2 ? 3.3 : 4.1; c.lineTo(cx + Math.cos(a) * rd * 1.45, cy - hop + Math.sin(a) * rd); }
      c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.stroke();
      for (const sd of [-1, 1]) {
        const ex = cx + f * 1.4 + sd * 1.7, ey = cy - 1 - hop;
        c.fillStyle = '#ffffff'; c.beginPath(); c.arc(ex, ey, 1.4, 0, 7); c.fill();
        c.fillStyle = COL.graphite; c.beginPath(); c.arc(ex + f * 0.4, ey, 0.7, 0, 7); c.fill();
      }
    } else {
      // a little bat, flapping inside its 10x10 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2 + 0.5, flap = Math.sin(frame * 0.4);
      c.fillStyle = '#4a3a62'; c.strokeStyle = COL.graphite; c.lineWidth = 0.6;
      for (const sd of [-1, 1]) {
        c.beginPath(); c.moveTo(cx + sd * 1.6, cy - 1); c.quadraticCurveTo(cx + sd * 4, cy - 3.5 - flap * 1.5, cx + sd * 5, cy - 0.5 - flap * 1.5);
        c.lineTo(cx + sd * 3.8, cy + 0.6); c.lineTo(cx + sd * 2.8, cy - 0.2); c.lineTo(cx + sd * 1.6, cy + 1.4); c.closePath(); c.fill(); c.stroke();
      }
      c.beginPath(); c.ellipse(cx, cy, 2.2, 3, 0, 0, 7); c.fill(); c.stroke();
      c.beginPath(); c.moveTo(cx - 1.8, cy - 2); c.lineTo(cx - 1.4, cy - 4.4); c.lineTo(cx - 0.4, cy - 2.6); c.moveTo(cx + 1.8, cy - 2); c.lineTo(cx + 1.4, cy - 4.4); c.lineTo(cx + 0.4, cy - 2.6); c.fill();
      c.fillStyle = '#ffd54a'; c.fillRect(cx - 1.3 + f * 0.3, cy - 1.2, 0.9, 0.9); c.fillRect(cx + 0.4 + f * 0.3, cy - 1.2, 0.9, 0.9);
    }
  }
'''

FLASHLIGHT_HAND = r'''    if (s.powers.flashlight && theme().dark && !p.swim) {
      // the flashlight, held out in front
      const hx = f > 0 ? p.x + p.w - 1 : p.x + 1, hy = p.y + 8.5;
      c.save(); c.translate(hx, hy); c.scale(f, 1);
      c.fillStyle = '#d64538'; c.fillRect(0, -1.6, 5, 3.2); c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.strokeRect(0, -1.6, 5, 3.2);
      c.fillStyle = '#fff3a0'; c.fillRect(5, -2.2, 1.6, 4.4); c.strokeRect(5, -2.2, 1.6, 4.4);
      c.restore();
    }
'''

NAILS = r'''      if (theme().spikes === 'nails') {
        // nails poking up through a floorboard
        for (let i = 0; i < 3; i++) {
          const nx = x + 3 + i * 5, tip = y + 5 + ((tx + i) % 2) * 1.5;
          c.strokeStyle = COL.graphite; c.lineWidth = 2; c.beginPath(); c.moveTo(nx, y + T - 3); c.lineTo(nx, tip + 2); c.stroke();
          c.strokeStyle = '#c9ced8'; c.lineWidth = 1; c.stroke();
          c.fillStyle = '#c9ced8'; c.beginPath(); c.moveTo(nx - 1.3, tip + 2.6); c.lineTo(nx, tip); c.lineTo(nx + 1.3, tip + 2.6); c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.stroke();
        }
        c.fillStyle = '#8a6a48'; c.fillRect(x, y + T - 3, T, 3); c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.strokeRect(x, y + T - 3, T, 3);
        continue;
      }
'''

FLASH_ICON = r'''    } else if (pw === 'flashlight') {
      // a red flashlight, shining
      c.fillStyle = 'rgba(255,236,140,.9)'; c.beginPath(); c.moveTo(9.6, 5.2); c.lineTo(14, 1.4); c.lineTo(14, 12.6); c.lineTo(9.6, 8.8); c.closePath(); c.fill();
      c.fillStyle = '#d64538'; c.fillRect(0.8, 5, 7.2, 4); c.strokeRect(0.8, 5, 7.2, 4);
      c.fillStyle = '#c9ced8'; c.beginPath(); c.moveTo(8, 4.6); c.lineTo(10, 3.6); c.lineTo(10, 10.4); c.lineTo(8, 9.4); c.closePath(); c.fill(); c.stroke();
      c.fillStyle = '#fff3a0'; c.fillRect(9.5, 4, 0.9, 6);
      c.fillStyle = COL.graphite; c.fillRect(3, 6.2, 1.6, 1.6);
'''

patch(G, [
    ("    { solid: '#b7d6e0', spikes: 'urchins', enemy: 'bath', mapBg: '#eef7fa' },\n",
     "    { solid: '#b7d6e0', spikes: 'urchins', enemy: 'bath', mapBg: '#eef7fa' },\n"
     "    { solid: '#a08a72', spikes: 'nails', enemy: 'attic', mapBg: '#f1ebe1', dark: true, dust: true },\n"),
    ("  const BATH = [", "  const ATTIC = ['hatch', 'boxes', 'rafters', 'trunk', 'roundwin', 'chimney', 'wardrobe', 'cobwebs', 'horse', 'oldlamp'];\n  const BATH = ["),
    ("[4, 9, 1, 11, 6, 2, 8, 0, 10, 5, 3, 7]]; // scrap id", "[4, 9, 1, 11, 6, 2, 8, 0, 10, 5, 3, 7], [7, 2, 10, 5, 0, 9, 3, 11, 6, 1, 8, 4]]; // scrap id"),
    ("buildPieces(8808)];", "buildPieces(8808), buildPieces(9393)];"),
    ("  const PAINTERS = [paintPicture, paintPicture2, paintPicture3, paintPicture4, paintPicture5, paintPicture6, paintPicture7, paintPicture8];",
     PICTURE9 + "  const PAINTERS = [paintPicture, paintPicture2, paintPicture3, paintPicture4, paintPicture5, paintPicture6, paintPicture7, paintPicture8, paintPicture9];"),
    ("    // world 8: bath time\n",
     "    // world 9: the attic\n"
     "    hatch: [['note', 1.5, 1.9, 'the attic! 12 more scraps'], ['note', 1.5, 2.85, 'it is so dark up here'], ['note', 5.2, 7.3, 'shadows everywhere...']],\n"
     "    boxes: [['note', 5.6, 1.2, 'something is hidden in the shadows'], ['web', 19, 1, 30, 1]],\n"
     "    rafters: [['note', 11, 1.9, 'the rafters'], ['note', 30.4, 1.9, 'a wall of shadow,'], ['note', 30.4, 2.85, 'too dark to get through'], ['web', 1, 1, 40, 0]],\n"
     "    trunk: [['note', 6, 1.9, \"grandpa's old trunk\"], ['note', 6, 2.85, 'what could be inside?']],\n"
     "    roundwin: [['note', 1.6, 4.9, 'the round window']],\n"
     "    chimney: [['note', 6.5, 1.9, 'the old chimney'], ['note', 6, 10.95, 'soot melts in the light too'], ['web', 19, 11, 30, 1]],\n"
     "    wardrobe: [['note', 11, 1.2, 'mothballs. phew!']],\n"
     "    cobwebs: [['note', 10.5, 1.2, 'cobweb corner'], ['note', 5.2, 9.2, 'careful...']],\n"
     "    horse: [['note', 7, 1.9, 'giddy up!'], ['rhorse', 15, 6.6]],\n"
     "    oldlamp: [['note', 1.5, 1.2, \"grandpa's reading lamp\"], ['lampG', 9.5, 7.25]],\n"
     "    // world 8: bath time\n"),
    ("hamper: '#efe6d6' }[st]",
     "hamper: '#efe6d6', hatch: '#e4d6bd', boxes: '#e8d8bc', rafters: '#e0d0b4', trunk: '#e6d5ba', roundwin: '#dcd2c4', chimney: '#dcc2b2', wardrobe: '#e2d3bf', cobwebs: '#ddd3c4', horse: '#e8dac2', oldlamp: '#e5d6bb' }[st]"),
    ("    } else if (BATH.includes(st)) {\n", ATTIC_PAPER + "    } else if (BATH.includes(st)) {\n"),
    ("      } else if (d[0] === 'duck') {\n", ATTIC_DECOR + "      } else if (d[0] === 'duck') {\n"),
    ("      if (theme().spikes === 'urchins') {\n", NAILS + "      if (theme().spikes === 'urchins') {\n"),
    ("  function drawBathEnemy(c, e, frame) {\n", ATTIC_FUNCS + "  function drawBathEnemy(c, e, frame) {\n"),
    ("    if (theme().enemy === 'bath') { drawBathEnemy(c, e, frame); return; }\n",
     "    if (theme().enemy === 'bath') { drawBathEnemy(c, e, frame); return; }\n    if (theme().enemy === 'attic') { drawAtticEnemy(c, e, frame); return; }\n"),
    ("      else if (code === TL.RAIN) drawRain(c, tx, ty, frame);\n",
     "      else if (code === TL.RAIN) drawRain(c, tx, ty, frame);\n      else if (code === TL.SHADOW) drawShadow(c, tx, ty, frame);\n"),
    ("    if (theme().fireflies && !REDUCED) drawFireflies(c, camX, camY, VW, VH, frame);\n",
     "    if (theme().fireflies && !REDUCED) drawFireflies(c, camX, camY, VW, VH, frame);\n    if (theme().dust && !REDUCED) drawDust(c, camX, camY, VW, VH, frame);\n"),
    ("    drawParts(c);\n", "    drawParts(c);\n    if (theme().dark) drawDark(c, camX, camY, VW, VH);\n"),
    ("    if (p.swim) {\n", FLASHLIGHT_HAND + "    if (p.swim) {\n"),
    ("        else if (code === 15) c.fillStyle = 'rgba(64,146,214,.5)';\n",
     "        else if (code === 15) c.fillStyle = 'rgba(64,146,214,.5)';\n        else if (code === 16) c.fillStyle = s.powers.flashlight ? 'rgba(58,49,80,.35)' : '#3a3150';\n"),
    ("    } else if (pw === 'snorkel') {\n", FLASH_ICON + "    } else if (pw === 'snorkel') {\n"),
    ("    snorkel: { name: 'The Snorkel',",
     "    flashlight: { name: 'The Flashlight', how: 'The attic is full of shadows so thick they are as solid as walls. Your flashlight melts them away, so you can walk, jump and fall right through. Careful: shadow floors melt under your feet too, and some of them hide nails.', kb: 'Nothing to press. It is always on.', touch: 'Nothing to press. It is always on.' },\n    snorkel: { name: 'The Snorkel',"),
    ("      ...(toolSeen('snorkel') ? [[P.snorkel,",
     "      ...(toolSeen('flashlight') ? [[P.flashlight, 'Flashlight', 'always on: shadows melt away in its light, shadow floors too']] : []),\n      ...(toolSeen('snorkel') ? [[P.snorkel,"),
    ("hamper: 'quiet' };",
     "hamper: 'quiet',\n    hatch: 'dusty', boxes: 'dusty', rafters: 'dusty', trunk: 'dusty', roundwin: 'dusty', chimney: 'under', wardrobe: 'dusty', cobwebs: 'dusty', horse: 'dusty', oldlamp: 'dusty' };"),
    ("rainHinted = false, waterHinted = false;", "rainHinted = false, waterHinted = false, shadowHinted = false;"),
    ("waterHinted = false; }", "waterHinted = false; shadowHinted = false; }"),
    ("    // a story door without the card: say so once per visit to that door\n",
     "    // pushing into a shadow wall without a light gets explained once\n"
     "    if (!s.powers.flashlight && !shadowHinted && !s.dead && (held.left || held.right)) {\n"
     "      const p = s.p, side = held.left ? Math.floor((p.x - 1) / T) : Math.floor((p.x + p.w + 1) / T);\n"
     "      if (tileAt(s, side, Math.floor((p.y + p.h / 2) / T)) === TL.SHADOW) { shadowHinted = true; SFX.play('nope'); toast('A wall of solid shadow. It is too dark to get through without a light.', 3000); }\n"
     "    }\n"
     "    // a story door without the card: say so once per visit to that door\n"),
])

patch(M, [
    ("  bubbles: {",
     "  dusty: {\n"
     "    title: 'Dust and Moonbeams', bpm: 92, div: 2, barLen: 6, swing: 0,\n"
     "    chords: 'Am F C G Am F E E F G C Am Dm E Am Am',\n"
     "    lead: { inst: 'box', vol: 0.26, notes: `\n"
     "      A4 - C5 - E5 - | F5 - - - C5 - | E5 - G5 - C6 - | B5 - - - G5 - |\n"
     "      A5 - E5 - C5 - | A4 - C5 - F5 - | G#5 - - - E5 - | B4 - - - - - |\n"
     "      C5 - F5 - A5 - | B5 - D6 - B5 - | C6 - G5 - E5 - | A5 - - - E5 - |\n"
     "      F5 - A5 - D6 - | B5 - G#5 - E5 - | A5 - - - C6 - | A5 - E5 - A4 - ` },\n"
     "    bass: { inst: 'bass', vol: 0.21, bar: 'R - - F - -' },\n"
     "    arp: { inst: 'pluck', vol: 0.06, bar: 'R F O F T F' },\n"
     "    drums: { div: 2, vol: 0.32, seq: 'A A A F A A A F A A A F A A A F', pats: { A: 'k.....', F: 'k...r.' } },\n"
     "  },\n"
     "  bubbles: {"),
])
print('ok')
