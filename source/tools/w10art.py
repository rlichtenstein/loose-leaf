"""World 10: Snow Day art, sound and UI.  Run once after w10.py."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
M = ROOT + '/src/music.js'

PICTURE10 = r'''  function paintPicture10(c) {
    // a snow day in the yard
    const g = c.createLinearGradient(0, 0, 0, 110); g.addColorStop(0, '#9cc3e6'); g.addColorStop(1, '#e3eef8'); c.fillStyle = g; c.fillRect(0, 0, PIC.W, PIC.H);
    c.fillStyle = 'rgba(255,250,225,.9)'; c.beginPath(); c.arc(206, 26, 12, 0, 7); c.fill();
    c.fillStyle = '#f4f8fc'; c.beginPath(); c.moveTo(0, 96); c.quadraticCurveTo(60, 70, 130, 90); c.quadraticCurveTo(190, 72, 240, 88); c.lineTo(240, 150); c.lineTo(0, 150); c.closePath(); c.fill();
    const pine = (px, py, k) => {
      c.fillStyle = '#6b4a32'; c.fillRect(px - 1.5 * k, py, 3 * k, 6 * k);
      for (let i = 0; i < 3; i++) { const w = (12 - i * 3) * k, ty = py - i * 7 * k; c.fillStyle = '#3f7a5a'; c.beginPath(); c.moveTo(px - w, ty); c.lineTo(px, ty - 11 * k); c.lineTo(px + w, ty); c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke(); c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(px - w * 0.5, ty - 5.5 * k); c.lineTo(px, ty - 11 * k); c.lineTo(px + w * 0.5, ty - 5.5 * k); c.closePath(); c.fill(); }
    };
    pine(152, 92, 1); pine(176, 90, 1.25); pine(232, 92, 1.1);
    // the house, with a warm window and snow on the roof
    c.fillStyle = '#c96a4a'; c.fillRect(0, 44, 44, 76); c.strokeStyle = COL.graphite; c.lineWidth = 1.1; c.strokeRect(0, 44, 44, 76);
    c.fillStyle = '#7a4a3a'; c.beginPath(); c.moveTo(-4, 46); c.lineTo(22, 24); c.lineTo(50, 46); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(-4, 46); c.lineTo(22, 24); c.lineTo(50, 46); c.lineTo(46, 49); c.quadraticCurveTo(22, 40, 0, 49); c.closePath(); c.fill();
    c.fillStyle = '#ffd56b'; c.fillRect(12, 62, 18, 16); c.strokeRect(12, 62, 18, 16); c.beginPath(); c.moveTo(21, 62); c.lineTo(21, 78); c.moveTo(12, 70); c.lineTo(30, 70); c.stroke();
    // the snowy ground
    c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(0, 116); c.quadraticCurveTo(120, 106, 240, 118); c.lineTo(240, 150); c.lineTo(0, 150); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(110,150,190,.7)'; c.lineWidth = 1; c.beginPath(); c.moveTo(0, 116); c.quadraticCurveTo(120, 106, 240, 118); c.stroke();
    // a snowman in a red scarf
    const ball = (x, y, r) => { c.fillStyle = '#ffffff'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.strokeStyle = 'rgba(80,110,140,.9)'; c.lineWidth = 1; c.stroke(); };
    ball(72, 104, 13); ball(72, 84, 10); ball(72, 68, 7.5);
    c.strokeStyle = '#6b4a32'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(63, 84); c.lineTo(52, 76); c.moveTo(81, 84); c.lineTo(93, 77); c.stroke();
    c.fillStyle = COL.graphite; for (const [ex, ey] of [[69.5, 66], [74.5, 66], [72, 81], [72, 86], [72, 100], [72, 106]]) { c.beginPath(); c.arc(ex, ey, 1.1, 0, 7); c.fill(); }
    c.fillStyle = '#ff8c2e'; c.beginPath(); c.moveTo(72, 68); c.lineTo(80, 69.5); c.lineTo(72, 70.5); c.closePath(); c.fill();
    c.fillStyle = '#d64538'; c.fillRect(64, 74, 16, 3.4); c.fillRect(75, 74, 3.4, 10);
    c.fillStyle = COL.graphite; c.fillRect(66, 58, 12, 3); c.fillRect(68, 50, 8, 9);
    // a snow fort of packed blocks
    for (let row = 0; row < 3; row++) for (let i = 0; i < 4 - row % 2; i++) { const bx = 168 + i * 12 + (row % 2) * 6, by = 104 - row * 8; c.fillStyle = '#f7fbff'; c.fillRect(bx, by, 12, 8); c.strokeStyle = 'rgba(80,120,160,.6)'; c.lineWidth = 0.8; c.strokeRect(bx, by, 12, 8); }
    // a red sled
    c.fillStyle = '#d64538'; rrect(c, 104, 118, 30, 6, 2); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1; c.stroke();
    c.strokeStyle = '#6b4a32'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(102, 127); c.lineTo(134, 127); c.quadraticCurveTo(140, 127, 138, 121); c.stroke();
    // the doodle in a bobble hat and red mittens, holding a snowball
    c.fillStyle = COL.hilite; c.fillRect(124, 96, 13, 15); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(124.6, 96.6, 11.8, 13.8);
    c.fillStyle = COL.graphite; c.fillRect(128.5, 100.5, 1.5, 2.2); c.fillRect(132, 100.5, 1.5, 2.2);
    c.lineWidth = 0.9; c.beginPath(); c.arc(131, 104.4, 2, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.fillStyle = '#3f7be0'; c.beginPath(); c.moveTo(123, 97); c.quadraticCurveTo(130.5, 86, 138, 97); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = '#ffffff'; c.beginPath(); c.arc(130.5, 88.5, 2.4, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#d64538'; c.beginPath(); c.ellipse(122, 105, 2.4, 3, 0, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.ellipse(140, 102, 2.4, 3, 0, 0, 7); c.fill(); c.stroke();
    c.fillStyle = '#ffffff'; c.beginPath(); c.arc(143, 97, 3.4, 0, 7); c.fill(); c.strokeStyle = 'rgba(80,110,140,.9)'; c.stroke();
    // falling snow
    const sr = mulberry(1010);
    for (let i = 0; i < 46; i++) { c.fillStyle = 'rgba(255,255,255,.95)'; c.beginPath(); c.arc(sr() * 240, sr() * 140, 0.7 + sr() * 1.1, 0, 7); c.fill(); }
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

SNOW_PAPER = r'''    } else if (SNOW.includes(st)) {
      // a pale winter sky, then a touch for each place
      const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, 'rgba(150,185,225,.35)'); g.addColorStop(1, 'rgba(255,255,255,.4)'); c.fillStyle = g; c.fillRect(x, y, w, h);
      if (st === 'icicles') {
        c.fillStyle = 'rgba(60,90,130,.12)'; for (let i = 0; i < 24; i++) { c.beginPath(); c.arc(x + rr() * w, y + rr() * h, 8 + rr() * 18, 0, 7); c.fill(); }
        c.fillStyle = 'rgba(170,210,235,.4)'; for (let gx = x + 6; gx < x + w; gx += 14 + rr() * 10) { const len = 10 + rr() * 22; c.beginPath(); c.moveTo(gx - 4, y); c.lineTo(gx, y + len); c.lineTo(gx + 4, y); c.closePath(); c.fill(); }
      } else {
        const base = y + h - 30;
        c.fillStyle = 'rgba(255,255,255,.6)'; c.beginPath(); c.moveTo(x, base);
        for (let gx = 0; gx <= w; gx += 16) c.lineTo(x + gx, base - 22 - Math.sin(gx / 55 + r.x0) * 14);
        c.lineTo(x + w, y + h); c.lineTo(x, y + h); c.closePath(); c.fill();
        if (st === 'pines' || st === 'sled' || st === 'snowman' || st === 'icepond') {
          for (let i = 0; i < 6; i++) { const px2 = x + 20 + rr() * (w - 40), py2 = base - 20 - rr() * 30, k = 0.7 + rr() * 0.6; c.fillStyle = 'rgba(60,110,85,.18)'; c.beginPath(); c.moveTo(px2 - 12 * k, py2); c.lineTo(px2, py2 - 30 * k); c.lineTo(px2 + 12 * k, py2); c.closePath(); c.fill(); }
        }
        if (st === 'snowdoor') {
          c.strokeStyle = 'rgba(160,110,90,.2)'; c.lineWidth = 1; for (let gy = y + 8; gy < base - 4; gy += 9) { c.beginPath(); c.moveTo(x, gy); c.lineTo(x + 120, gy); c.stroke(); }
          c.fillStyle = 'rgba(140,90,60,.25)'; c.fillRect(x + 50, base - 70, 40, 66); c.fillStyle = 'rgba(255,214,107,.45)'; c.fillRect(x + 58, base - 62, 24, 18);
        }
        if (st === 'icepond') { c.strokeStyle = 'rgba(120,170,210,.35)'; c.lineWidth = 0.8; for (let i = 0; i < 8; i++) { const sx = x + 20 + rr() * (w - 60), sy = y + h - 22 + rr() * 6; c.beginPath(); c.ellipse(sx, sy, 14 + rr() * 16, 2.4, (rr() - 0.5) * 0.4, 0, Math.PI * 1.4); c.stroke(); } }
        if (st === 'summit' || st === 'glacier') { c.fillStyle = 'rgba(255,250,220,.55)'; c.beginPath(); c.arc(x + w * 0.78, y + 30, 14, 0, 7); c.fill(); }
        if (st === 'igloo') { c.strokeStyle = 'rgba(140,200,180,.25)'; c.lineWidth = 6; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(x, y + 24 + k * 9); c.quadraticCurveTo(x + w / 2, y + 4 + k * 9, x + w, y + 26 + k * 9); c.stroke(); } }
      }
'''

SNOW_DECOR = r'''      } else if (d[0] === 'snowman') {
        // a little snowman standing on the ground at x, y
        for (const [oy, rd] of [[-9, 9], [-24, 7], [-35, 5]]) { c.fillStyle = 'rgba(255,255,255,.95)'; c.beginPath(); c.arc(x, y + oy, rd, 0, 7); c.fill(); c.strokeStyle = 'rgba(80,110,140,.55)'; c.lineWidth = 0.8; c.stroke(); }
        c.fillStyle = 'rgba(46,45,53,.8)'; c.beginPath(); c.arc(x - 1.8, y - 36, 0.8, 0, 7); c.arc(x + 1.8, y - 36, 0.8, 0, 7); c.fill();
        c.fillStyle = '#ff8c2e'; c.beginPath(); c.moveTo(x, y - 34.5); c.lineTo(x + 5, y - 33.8); c.lineTo(x, y - 33); c.closePath(); c.fill();
        c.fillStyle = 'rgba(214,69,56,.85)'; c.fillRect(x - 6, y - 30.5, 12, 2.4);
        c.strokeStyle = 'rgba(107,74,50,.8)'; c.lineWidth = 1; c.beginPath(); c.moveTo(x - 6, y - 24); c.lineTo(x - 13, y - 29); c.moveTo(x + 6, y - 24); c.lineTo(x + 13, y - 29); c.stroke();
      } else if (d[0] === 'sledge') {
        c.fillStyle = 'rgba(214,69,56,.75)'; rrect(c, x, y, 26, 5, 2); c.fill();
        c.strokeStyle = 'rgba(107,74,50,.8)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(x - 2, y + 8); c.lineTo(x + 26, y + 8); c.quadraticCurveTo(x + 31, y + 8, x + 29, y + 3); c.stroke();
'''

SNOW_FUNCS = r'''  function drawSnow(c, camX, camY, VW, VH, frame) {
    // snow drifting down outdoors
    world.rooms.forEach((r, ri) => {
      if (r.paper === 'icicles' || r.px >= camX + VW || r.px + r.pw <= camX || r.py >= camY + VH || r.py + r.ph <= camY) return;
      const rr = mulberry(ri * 811 + 3), n = Math.round(r.pw * r.ph / 2400);
      c.fillStyle = 'rgba(255,255,255,.9)';
      for (let i = 0; i < n; i++) {
        const bx = rr() * r.pw, sp = 0.25 + rr() * 0.35, ph = rr() * r.ph, sz = 0.7 + rr() * 1.1, sw = rr() * 6.28;
        const fy = r.py + ((ph + frame * sp) % r.ph), fx = r.px + bx + Math.sin(frame * 0.02 + sw) * 6;
        c.beginPath(); c.arc(fx, fy, sz, 0, 7); c.fill();
      }
    });
  }
  function drawSnowEnemy(c, e, frame) {
    const f = e.type === 'crawl' ? (e.vx > 0 ? 1 : -1) : (Math.sin(e.t * 0.05) > 0 ? 1 : -1);
    if (e.type === 'crawl') {
      // a grumpy rolling snowball, filling its 12x8 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, rot = e.x * 0.3;
      c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(cx, cy, 5.9, 4, 0, 0, 7); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
      c.strokeStyle = 'rgba(110,160,205,.7)'; c.lineWidth = 0.6;
      for (let i = 0; i < 3; i++) { const a = rot + i * 2.1; c.beginPath(); c.moveTo(cx + Math.cos(a) * 1.5, cy + Math.sin(a) * 1); c.lineTo(cx + Math.cos(a) * 4.8, cy + Math.sin(a) * 3.2); c.stroke(); }
      const fx = cx + f * 1.8;
      c.fillStyle = COL.graphite; c.fillRect(fx - 1.7, cy - 1.3, 1, 1.3); c.fillRect(fx + 0.7, cy - 1.3, 1, 1.3);
      c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.beginPath(); c.moveTo(fx - 2.1, cy - 2.4); c.lineTo(fx - 0.6, cy - 1.8); c.moveTo(fx + 2.1, cy - 2.4); c.lineTo(fx + 0.6, cy - 1.8); c.stroke();
    } else {
      // a spinning snowflake with little eyes, inside its 10x10 box
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, a0 = frame * 0.04;
      c.strokeStyle = '#6fa9d6'; c.lineWidth = 1.3; c.lineCap = 'round';
      for (let i = 0; i < 3; i++) { const a = a0 + i * Math.PI / 3; c.beginPath(); c.moveTo(cx - Math.cos(a) * 4.6, cy - Math.sin(a) * 4.6); c.lineTo(cx + Math.cos(a) * 4.6, cy + Math.sin(a) * 4.6); c.stroke(); }
      c.lineWidth = 0.8;
      for (let i = 0; i < 6; i++) { const a = a0 + i * Math.PI / 3, ex = cx + Math.cos(a) * 3.2, ey = cy + Math.sin(a) * 3.2; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex + Math.cos(a + 0.8) * 1.6, ey + Math.sin(a + 0.8) * 1.6); c.moveTo(ex, ey); c.lineTo(ex + Math.cos(a - 0.8) * 1.6, ey + Math.sin(a - 0.8) * 1.6); c.stroke(); }
      c.lineCap = 'butt';
      c.fillStyle = '#ffffff'; c.beginPath(); c.arc(cx, cy, 2.3, 0, 7); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.stroke();
      c.fillStyle = COL.graphite; c.fillRect(cx - 1.2 + f * 0.3, cy - 0.6, 0.8, 0.9); c.fillRect(cx + 0.4 + f * 0.3, cy - 0.6, 0.8, 0.9);
    }
  }
'''

HOLLY = r'''      if (theme().spikes === 'holly') {
        // prickly holly leaves with red berries, poking out of the snow
        for (const [lx, ang] of [[x + 4.5, -0.5], [x + 11.5, 0.5]]) {
          c.save(); c.translate(lx, y + 13); c.rotate(ang);
          c.fillStyle = '#2f7a46'; c.beginPath(); c.moveTo(0, 2);
          for (const [px2, py2] of [[-2.4, 0.5], [-3.8, -1.8], [-2, -3.4], [-3, -5.8], [0, -8.4], [3, -5.8], [2, -3.4], [3.8, -1.8], [2.4, 0.5]]) c.lineTo(px2, py2);
          c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.stroke();
          c.restore();
        }
        c.fillStyle = '#d64538'; for (const [bx, by] of [[x + 7, y + 12.5], [x + 9.2, y + 12], [x + 8.1, y + 14]]) { c.beginPath(); c.arc(bx, by, 1.4, 0, 7); c.fill(); }
        c.fillStyle = '#ffffff'; c.beginPath(); c.ellipse(x + 8, y + T - 1, 8, 2, 0, 0, 7); c.fill();
        continue;
      }
'''

SNOWCAP = r'''    if (theme().snowcap) {
      // snow piled on every top surface
      for (let ty = r.y0; ty < r.y0 + r.th; ty++) for (let tx = r.x0; tx < r.x0 + r.tw; tx++) {
        if (at(tx, ty) !== 1 || at(tx, ty - 1) === 1 || at(tx, ty - 1) === TL.ICE) continue;
        const x = tx * T, y = ty * T, er = mulberry(tx * 131 + ty * 977), b1 = er() * 1.5, b2 = er() * 1.5;
        c.fillStyle = '#ffffff'; c.beginPath(); c.moveTo(x, y + 3.5); c.quadraticCurveTo(x + 4, y - 2 - b1, x + 8, y + 0.5); c.quadraticCurveTo(x + 12, y - 2 - b2, x + T, y + 3.5); c.lineTo(x + T, y + 4.5); c.lineTo(x, y + 4.5); c.closePath(); c.fill();
        c.strokeStyle = 'rgba(110,150,190,.6)'; c.lineWidth = 0.8; c.beginPath(); c.moveTo(x, y + 3.5); c.quadraticCurveTo(x + 4, y - 2 - b1, x + 8, y + 0.5); c.quadraticCurveTo(x + 12, y - 2 - b2, x + T, y + 3.5); c.stroke();
      }
    }
'''

MITTEN_ICON = r'''    } else if (pw === 'mittens') {
      // a pair of red mittens
      for (const [ox, rot, th] of [[4.3, -0.25, -3], [9.7, 0.25, 3]]) {
        c.save(); c.translate(ox, 6.6); c.rotate(rot);
        c.fillStyle = '#d64538'; rrect(c, -2.8, -5.2, 5.6, 8, 2.6); c.fill(); c.stroke();
        c.beginPath(); c.ellipse(th, -0.4, 1.4, 2.2, 0, 0, 7); c.fill(); c.stroke();
        c.fillStyle = '#ffffff'; c.fillRect(-3, 2.6, 6, 2.6); c.strokeRect(-3, 2.6, 6, 2.6);
        c.restore();
      }
'''

TAPE_OLD = r'''      // a strip of tape holds the doodle to the wall
      const tx = p.wallDir > 0 ? p.x + p.w : p.x;
      c.save(); c.translate(tx, p.y + 6); c.rotate(0.3 * p.wallDir);
      c.fillStyle = 'rgba(240,226,170,.95)'; c.fillRect(-2.2, -4.5, 4.4, 9);
      c.strokeStyle = 'rgba(120,100,50,.7)'; c.lineWidth = 0.6; c.strokeRect(-2.2, -4.5, 4.4, 9); c.restore();
'''
TAPE_NEW = r'''      // a strip of tape holds the doodle to the wall (a red mitten grips the ice)
      const tx = p.wallDir > 0 ? p.x + p.w : p.x;
      const icy = tileAt(s, Math.floor((p.wallDir > 0 ? p.x + p.w + 1 : p.x - 1) / T), Math.floor((p.y + p.h / 2) / T)) === TL.ICE;
      c.save(); c.translate(tx, p.y + 6);
      if (icy) {
        c.fillStyle = '#d64538'; rrect(c, -2.6, -4.4, 5.2, 7.2, 2.4); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.stroke();
        c.beginPath(); c.ellipse(-p.wallDir * 2.4, -0.4, 1.3, 2, 0, 0, 7); c.fill(); c.stroke();
        c.fillStyle = '#ffffff'; c.fillRect(-2.8, 2.6, 5.6, 2); c.strokeRect(-2.8, 2.6, 5.6, 2);
      } else {
        c.rotate(0.3 * p.wallDir);
        c.fillStyle = 'rgba(240,226,170,.95)'; c.fillRect(-2.2, -4.5, 4.4, 9);
        c.strokeStyle = 'rgba(120,100,50,.7)'; c.lineWidth = 0.6; c.strokeRect(-2.2, -4.5, 4.4, 9);
      }
      c.restore();
'''

patch(G, [
    ("    { solid: '#a08a72', spikes: 'nails', enemy: 'attic', mapBg: '#f1ebe1', dark: true, dust: true },\n",
     "    { solid: '#a08a72', spikes: 'nails', enemy: 'attic', mapBg: '#f1ebe1', dark: true, dust: true },\n"
     "    { solid: '#e9eff6', spikes: 'holly', enemy: 'snow', mapBg: '#f3f7fb', snowfall: true, snowcap: true },\n"),
    ("  const ATTIC = [", "  const SNOW = ['snowdoor', 'icepond', 'sled', 'pines', 'snowman', 'fort', 'icicles', 'summit', 'igloo', 'glacier'];\n  const ATTIC = ["),
    ("[7, 2, 10, 5, 0, 9, 3, 11, 6, 1, 8, 4]]; // scrap id", "[7, 2, 10, 5, 0, 9, 3, 11, 6, 1, 8, 4], [3, 8, 0, 6, 11, 1, 9, 4, 10, 2, 7, 5]]; // scrap id"),
    ("buildPieces(9393)];", "buildPieces(9393), buildPieces(1010)];"),
    ("paintPicture8, paintPicture9];", "paintPicture8, paintPicture9, paintPicture10];"),
    ("  const PAINTERS = [", PICTURE10 + "  const PAINTERS = ["),
    ("    // world 9: the attic\n",
     "    // world 10: snow day\n"
     "    snowdoor: [['note', 1.5, 1.9, 'snow day! 12 more scraps'], ['note', 1.5, 2.85, 'bundle up, it is cold out here'], ['note', 9.4, 7.2, 'holly is prickly']],\n"
     "    icepond: [['note', 4.4, 1.2, 'the pond is frozen solid']],\n"
     "    sled: [['note', 7, 1.9, 'wheee!'], ['sledge', 3.6, 9.3]],\n"
     "    pines: [['note', 8.6, 1.2, 'shhh, the woods are asleep']],\n"
     "    snowman: [['note', 12.6, 4.9, 'too slippery to climb'], ['snowman', 16.5, 10]],\n"
     "    fort: [['note', 1.4, 1.9, 'no grown-ups allowed'], ['note', 13.4, 1.9, 'the snow fort']],\n"
     "    icicles: [['note', 7, 1.2, 'the top of the cave'], ['note', 7, 18.2, 'icicle cave'], ['note', 6.4, 19.9, 'ice all the way up...']],\n"
     "    summit: [['note', 6.6, 1.2, 'the top of the hill!']],\n"
     "    igloo: [['note', 14.2, 2.9, 'brrr!']],\n"
     "    glacier: [['note', 1.5, 1.2, 'the big ice wall'], ['note', 1.5, 18.9, 'way, way up there...']],\n"
     "    // world 9: the attic\n"),
    ("oldlamp: '#e5d6bb' }[st]",
     "oldlamp: '#e5d6bb', snowdoor: '#dde8f2', icepond: '#d8e6f2', sled: '#dfeaf5', pines: '#d6e4f0', snowman: '#dde9f4', fort: '#dbe8f4', icicles: '#c9d6e6', summit: '#d3e2f2', igloo: '#d6e5f3', glacier: '#cfdfef' }[st]"),
    ("    } else if (ATTIC.includes(st)) {\n", SNOW_PAPER + "    } else if (ATTIC.includes(st)) {\n"),
    ("      } else if (d[0] === 'web') {\n", SNOW_DECOR + "      } else if (d[0] === 'web') {\n"),
    ("      if (theme().spikes === 'nails') {\n", HOLLY + "      if (theme().spikes === 'nails') {\n"),
    ("      if (at(tx + 1, ty) !== 1) { c.lineWidth = 1.4; sketchLine(c, x + T - 0.6, y, x + T - 0.6, y + T, er, 0.6); }\n    }\n",
     "      if (at(tx + 1, ty) !== 1) { c.lineWidth = 1.4; sketchLine(c, x + T - 0.6, y, x + T - 0.6, y + T, er, 0.6); }\n    }\n" + SNOWCAP),
    ("  function drawWeb(c, x, y, size, dir) {\n", SNOW_FUNCS + "  function drawWeb(c, x, y, size, dir) {\n"),
    ("    if (theme().enemy === 'attic') { drawAtticEnemy(c, e, frame); return; }\n",
     "    if (theme().enemy === 'attic') { drawAtticEnemy(c, e, frame); return; }\n    if (theme().enemy === 'snow') { drawSnowEnemy(c, e, frame); return; }\n"),
    ("    if (theme().dust && !REDUCED) drawDust(c, camX, camY, VW, VH, frame);\n",
     "    if (theme().dust && !REDUCED) drawDust(c, camX, camY, VW, VH, frame);\n    if (theme().snowfall && !REDUCED) drawSnow(c, camX, camY, VW, VH, frame);\n"),
    (TAPE_OLD, TAPE_NEW),
    ("    } else if (pw === 'flashlight') {\n", MITTEN_ICON + "    } else if (pw === 'flashlight') {\n"),
    ("    flashlight: { name: 'The Flashlight',",
     "    mittens: { name: 'Mittens', how: 'Warm, grippy mittens! Tape will not stick to ice, but with mittens on you can grab an icy wall and climb it, just like climbing with tape. Push into an ice wall while you are in the air to grab on, then keep holding toward it and press jump to climb.', kb: 'Hold ← or → into an ice wall, then press Space to climb.', touch: 'Hold the arrow toward an ice wall, then tap Jump to climb.' },\n    flashlight: { name: 'The Flashlight',"),
    ("    if (toolSeen('snorkel')) items.push(['Space / ↓', 'in water: swim', P.snorkel]);\n",
     "    if (toolSeen('snorkel')) items.push(['Space / ↓', 'in water: swim', P.snorkel]);\n    if (toolSeen('mittens')) items.push(['Space', 'on ice: climb', P.mittens]);\n"),
    ("      ...(toolSeen('flashlight') ? [[P.flashlight,",
     "      ...(toolSeen('mittens') ? [[P.mittens, 'Climb ice', t ? 'hold the arrow into an ice wall, tap Jump' : 'hold ← or → into an ice wall, press Space']] : []),\n      ...(toolSeen('flashlight') ? [[P.flashlight,"),
    ("oldlamp: 'dusty' };",
     "oldlamp: 'dusty',\n    snowdoor: 'snowday', icepond: 'snowday', sled: 'snowday', pines: 'snowday', snowman: 'snowday', fort: 'snowday', icicles: 'coldsnap', summit: 'snowday', igloo: 'snowday', glacier: 'snowday' };"),
    ("waterHinted = false, shadowHinted = false;", "waterHinted = false, shadowHinted = false, iceHinted = false;"),
    ("shadowHinted = false; }", "shadowHinted = false; iceHinted = false; }"),
    ("    // pushing into a shadow wall without a light gets explained once\n",
     "    // trying to tape onto ice in the snow gets explained once\n"
     "    if (theme().snowcap && !s.powers.mittens && !iceHinted && !s.dead && !s.p.onGround && (held.left || held.right)) {\n"
     "      const p = s.p, side = held.left ? Math.floor((p.x - 1) / T) : Math.floor((p.x + p.w + 1) / T);\n"
     "      if (tileAt(s, side, Math.floor((p.y + p.h / 2) / T)) === TL.ICE) { iceHinted = true; toast('Tape will not stick to ice. You need a better grip.', 2800); }\n"
     "    }\n"
     "    // pushing into a shadow wall without a light gets explained once\n"),
])

patch(M, [
    ("  dusty: {",
     "  snowday: {\n"
     "    title: 'Snow Day!', bpm: 120, div: 2, barLen: 8, swing: 0.1,\n"
     "    chords: 'D Bm G A D Bm Em A G A F#m Bm Em A D D',\n"
     "    lead: { inst: 'box', vol: 0.27, notes: `\n"
     "      F#5 . A5 . D6 - A5 . | B5 . F#5 . D5 - - . | G5 . B5 . D6 . B5 . | A5 - - . E5 . C#5 . |\n"
     "      D5 . F#5 . A5 . D6 . | F#5 - D5 . B4 - - . | E5 . G5 . B5 . G5 . | A5 - - . C#6 . E6 . |\n"
     "      D6 . B5 . G5 . B5 . | C#6 . A5 . E5 . A5 . | F#5 . A5 . C#6 - A5 . | B5 - - . F#5 . D5 . |\n"
     "      E5 . G5 . B5 . E6 . | C#6 . A5 . E5 . C#5 . | D5 - F#5 - A5 - D6 . | D6 . A5 . F#5 . D5 . ` },\n"
     "    bass: { inst: 'bass', vol: 0.22, bar: 'R . F . R . F .' },\n"
     "    comp: { inst: 'chk', vol: 0.07, bar: '. X . X . X . X' },\n"
     "    drums: { div: 4, vol: 0.6, seq: 'A A A A A A A F A A A A A A A F', pats: {\n"
     "      A: 'k.hhh.hhk.hhh.hh', F: 'k.hhh.hhk.t.rrrr' } },\n"
     "  },\n"
     "  dusty: {"),
])
print('ok')
