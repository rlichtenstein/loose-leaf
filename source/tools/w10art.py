"""Art, sound, notes and hints for the reworked World 10: snow globes that swap the weather, pond ice that thaws into
water, icicles that melt away and grow back."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

G = __file__.rsplit('/', 2)[0] + '/src/game.js'
if 'function drawGlobe' in open(G).read():
    print('already applied'); sys.exit(0)

FROST = r'''  function drawGlobe(c, e, frame) {
    // a snow globe on a little wooden stand: snow swirling inside while it snows, a small sun while it is sunny
    const x = e.x, y = e.y, cx = x + 6, cy = y + 6.4, sunny = !!s.thaw;
    c.save();
    c.fillStyle = '#8a4b2e'; c.beginPath(); c.moveTo(x + 1, y + 15); c.lineTo(x + 11, y + 15); c.lineTo(x + 9.6, y + 11.2); c.lineTo(x + 2.4, y + 11.2); c.closePath(); c.fill();
    c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.stroke();
    c.fillStyle = '#c9925d'; c.fillRect(x + 2.6, y + 12.4, 6.8, 1);
    const g = c.createRadialGradient(cx - 2, cy - 2, 1, cx, cy, 6.4);
    g.addColorStop(0, sunny ? 'rgba(255,248,214,.95)' : 'rgba(240,250,255,.95)'); g.addColorStop(1, sunny ? 'rgba(255,214,140,.75)' : 'rgba(150,200,235,.75)');
    c.fillStyle = g; c.beginPath(); c.arc(cx, cy, 5.6, 0, 7); c.fill();
    c.save(); c.beginPath(); c.arc(cx, cy, 5.6, 0, 7); c.clip();
    c.fillStyle = '#ffffff'; c.fillRect(x, cy + 2.6, 12, 4);
    c.fillStyle = '#3f8f4e'; c.beginPath(); c.moveTo(cx - 2.4, cy + 2.8); c.lineTo(cx + 2.4, cy + 2.8); c.lineTo(cx, cy - 2.6); c.closePath(); c.fill();
    if (sunny) {
      c.fillStyle = '#f5b72f'; c.beginPath(); c.arc(cx + 2.6, cy - 2.6, 1.5, 0, 7); c.fill();
    } else {
      c.fillStyle = '#ffffff';
      for (let i = 0; i < 6; i++) { const a = i * 1.05 + (REDUCED ? 0 : frame * 0.03), r = 1.5 + (i % 3) * 1.3; c.beginPath(); c.arc(cx + Math.cos(a) * r, cy - 0.8 + Math.sin(a) * r * 0.8, 0.55, 0, 7); c.fill(); }
    }
    c.restore();
    c.strokeStyle = COL.graphite; c.lineWidth = 0.8; c.beginPath(); c.arc(cx, cy, 5.6, 0, 7); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 0.9; c.beginPath(); c.arc(cx - 1.2, cy - 1.4, 3.4, Math.PI * 1.05, Math.PI * 1.45); c.stroke();
    c.restore();
  }
  function drawFrost(c, tx, ty, code, frame) {
    // weather tiles: pond ice (water while it is sunny) and icicles (gone while it is sunny, a faint outline shows where)
    const i = ty * world.W + tx, base = world.tiles[i], x = tx * T, y = ty * T;
    const iceAt = (a, b) => { const v = tileAt(s, a, b); return v === TL.ICE || v === TL.SOLID; };
    if (code === TL.EMPTY) {
      if (base !== TL.ICICLE) return;
      c.save(); c.setLineDash([2, 2]); c.strokeStyle = 'rgba(110,170,215,.45)'; c.lineWidth = 0.7; c.strokeRect(x + 0.5, y + 0.5, T - 1, T - 1); c.restore();
      return;
    }
    if (code !== TL.ICE) return;
    const er = mulberry(tx * 613 + ty * 997);
    if (base === TL.FROST) {
      const g = c.createLinearGradient(x, y, x, y + T);
      g.addColorStop(0, '#e3f4fd'); g.addColorStop(1, '#a9d4ee');
      c.fillStyle = g; c.fillRect(x, y, T, T);
      // frozen ripples, so it reads as a pond that froze
      c.strokeStyle = 'rgba(70,140,190,.35)'; c.lineWidth = 0.7; c.beginPath();
      const yy = y + 5 + er() * 6; c.moveTo(x + 1, yy); c.quadraticCurveTo(x + 5, yy - 2, x + 8, yy); c.quadraticCurveTo(x + 11, yy + 2, x + 15, yy); c.stroke();
      if (er() < 0.4) { c.fillStyle = 'rgba(255,255,255,.75)'; c.beginPath(); c.arc(x + 3 + er() * 10, y + 4 + er() * 8, 0.9, 0, 7); c.fill(); }
    } else {
      const g = c.createLinearGradient(x, y, x + T, y + T);
      g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#cfe8f6');
      c.fillStyle = g; c.fillRect(x, y, T, T);
      c.strokeStyle = 'rgba(120,175,210,.4)'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(x + 3 + er() * 4, y + 2); c.lineTo(x + 4 + er() * 4, y + 13); c.stroke();
      if (!iceAt(tx, ty + 1)) {
        // icicles hanging off the bottom
        c.fillStyle = '#e6f4fc'; c.strokeStyle = '#6d9fbf'; c.lineWidth = 0.6;
        for (const ix of [2.5, 7.5, 12]) { const L = 3 + er() * 3; c.beginPath(); c.moveTo(x + ix - 1.6, y + T - 0.5); c.lineTo(x + ix + 1.6, y + T - 0.5); c.lineTo(x + ix, y + T + L); c.closePath(); c.fill(); c.stroke(); }
      }
    }
    c.strokeStyle = '#4f7f98'; c.lineWidth = 1.2; c.beginPath();
    if (!iceAt(tx, ty - 1)) { c.moveTo(x, y + 0.6); c.lineTo(x + T, y + 0.6); }
    if (!iceAt(tx, ty + 1)) { c.moveTo(x, y + T - 0.6); c.lineTo(x + T, y + T - 0.6); }
    if (!iceAt(tx - 1, ty)) { c.moveTo(x + 0.6, y); c.lineTo(x + 0.6, y + T); }
    if (!iceAt(tx + 1, ty)) { c.moveTo(x + T - 0.6, y); c.lineTo(x + T - 0.6, y + T); }
    c.stroke();
    if (!iceAt(tx, ty - 1)) { c.fillStyle = '#ffffff'; for (let k = 1; k < T; k += 4) { c.beginPath(); c.arc(x + k + 1, y + 1, 1.5, 0, 7); c.fill(); } }
  }
  function drawSunny(c, camX, camY, VW, VH, frame) {
    // the sun is out: a warm wash and a few drips of meltwater
    c.fillStyle = 'rgba(255,214,120,.09)'; c.fillRect(camX, camY, VW, VH);
    if (REDUCED) return;
    c.fillStyle = 'rgba(120,190,235,.7)';
    world.rooms.forEach((r, ri) => {
      if (r.px >= camX + VW || r.px + r.pw <= camX || r.py >= camY + VH || r.py + r.ph <= camY) return;
      const rr = mulberry(ri * 977 + 11), n = Math.round(r.pw * r.ph / 9000);
      for (let i = 0; i < n; i++) { const bx = r.px + rr() * r.pw, ph = rr() * r.ph, fy = r.py + ((ph + frame * 1.6) % r.ph); c.fillRect(bx, fy, 0.9, 2.4); }
    });
  }
'''

patch(G, [
 ("  function drawTap(c, e, frame) {\n", FROST + "  function drawTap(c, e, frame) {\n"),
 ("      const code = tileAt(s, tx, ty);\n      if (code === TL.WIND) drawWind(c, tx, ty, frame);\n",
  "      const code = tileAt(s, tx, ty);\n      if (world.frostAt && world.frostAt[ty * world.W + tx]) { if (code !== TL.WATER) drawFrost(c, tx, ty, code, frame); }\n      else if (code === TL.WIND) drawWind(c, tx, ty, frame);\n"),
 ("    if (theme().snowfall && !REDUCED) drawSnow(c, camX, camY, VW, VH, frame);\n",
  "    if (theme().snowfall && !REDUCED && !s.thaw) drawSnow(c, camX, camY, VW, VH, frame);\n    if (theme().snowfall && s.thaw) drawSunny(c, camX, camY, VW, VH, frame);\n"),
 ("      else if (e.k === 'lamp') drawLamp(c, e, frame);\n    }\n", "      else if (e.k === 'lamp') drawLamp(c, e, frame);\n      else if (e.k === 'globe') drawGlobe(c, e, frame);\n    }\n"),
 ("      } else if (e.k === 'lamp') {\n        c.fillStyle = lampLit(e) ? '#f2c230' : '#8d8a9c'; c.beginPath(); c.arc(ex, ey, 0.55, 0, 7); c.fill();\n",
  "      } else if (e.k === 'lamp') {\n        c.fillStyle = lampLit(e) ? '#f2c230' : '#8d8a9c'; c.beginPath(); c.arc(ex, ey, 0.55, 0, 7); c.fill();\n"
  "      } else if (e.k === 'globe') {\n        c.fillStyle = s.thaw ? '#f5b72f' : '#cfe8f6'; c.beginPath(); c.arc(ex, ey, 0.7, 0, 7); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.15; c.stroke();\n"),
 ("world.tiles.indexOf(TL.WON) >= 0 || world.tiles.indexOf(TL.WOFF) >= 0;",
  "world.tiles.indexOf(TL.WON) >= 0 || world.tiles.indexOf(TL.WOFF) >= 0 || world.tiles.indexOf(TL.FROST) >= 0;"),
 ("      tapOn() {",
  "      globeThaw() { tone(660, 990, 0.09, 'triangle', 0.035); setTimeout(() => tone(990, 1480, 0.12, 'triangle', 0.03), 70); },\n"
  "      globeFreeze() { tone(1760, 1320, 0.07, 'sine', 0.035); setTimeout(() => tone(1320, 880, 0.12, 'sine', 0.03), 70); },\n"
  "      tapOn() {"),
 ("      case 'lamp': SFX.play('lamp');",
  "      case 'globe': SFX.play(e.data.thaw ? 'globeThaw' : 'globeFreeze'); { const gl = world.ents.find(o => o.k === 'globe' && o.id === e.data.id); if (gl) burst(gl.x + 6, gl.y + 6, 10, { cols: e.data.thaw ? ['#ffd36b', '#fff4c9'] : ['#ffffff', '#cfe8f6'], kind: 'spark', size: 1.4, sp: 1, g: 0.03, life: 24 }); }\n"
  "        if (!globeHinted) { globeHinted = true; toast(e.data.thaw ? 'You shook the snow globe and the sun came out! Every frozen pond is water now, and the icicles have melted. Shake a globe again to make it snow.' : 'You shook the snow globe and it started to snow! The water froze and the icicles grew back. Shake a globe again for sunshine.', 4600); } break;\n"
  "      case 'lamp': SFX.play('lamp');"),
 ("tapHinted = false, lampHinted = false;", "tapHinted = false, lampHinted = false, globeHinted = false;"),
 ("tapHinted = false; lampHinted = false; }", "tapHinted = false; lampHinted = false; globeHinted = false; }"),
 # wall notes for the new rooms
 ("    snowdoor: [['note', 1.5, 1.9, 'snow day! 12 more scraps'], ['note', 1.5, 2.85, 'bundle up, it is cold out here'], ['note', 9.4, 7.2, 'holly is prickly']],\n"
  "    icepond: [['note', 4.4, 1.2, 'the pond is frozen solid']],\n"
  "    sled: [['note', 7, 1.9, 'wheee!'], ['sledge', 3.6, 9.3]],\n"
  "    pines: [['note', 8.6, 1.2, 'shhh, the woods are asleep']],\n"
  "    snowman: [['note', 12.6, 4.9, 'too slippery to climb'], ['snowman', 16.5, 10]],\n"
  "    fort: [['note', 1.4, 1.9, 'no grown-ups allowed'], ['note', 13.4, 1.9, 'the snow fort']],\n"
  "    icicles: [['note', 7, 1.2, 'the top of the cave'], ['note', 7, 18.2, 'icicle cave'], ['note', 6.4, 19.9, 'ice all the way up...']],\n"
  "    summit: [['note', 6.6, 1.2, 'the top of the hill!']],\n"
  "    igloo: [['note', 14.2, 2.9, 'brrr!']],\n"
  "    glacier: [['note', 1.5, 1.2, 'the big ice wall'], ['note', 1.5, 18.9, 'way, way up there...']],\n",
  "    snowdoor: [['note', 5.4, 1.4, 'snow day! 12 more scraps'], ['note', 5.4, 2.35, 'shake a snow globe...']],\n"
  "    icepond: [['note', 8.6, 1.4, 'the frozen pond'], ['note', 8.6, 2.35, 'something green is under the ice']],\n"
  "    sled: [['note', 1.6, 7.2, 'a bolt stuck in a snowball!'], ['sledge', 15.4, 9.3]],\n"
  "    pines: [['note', 1.5, 1.4, 'shhh, the woods are asleep'], ['note', 1.5, 2.35, 'icicles grow back when it snows']],\n"
  "    snowman: [['note', 10.6, 2.2, 'a frozen waterfall'], ['snowman', 17.2, 10]],\n"
  "    fort: [['note', 1.4, 1.9, 'no grown-ups allowed'], ['note', 1.4, 2.85, 'the snow fort'], ['note', 1.4, 5.2, 'a globe frozen in the icicle?']],\n"
  "    icicles: [['note', 7.6, 8.2, 'icicle cave']],\n"
  "    summit: [['note', 1.6, 1.4, 'the top of the hill!']],\n"
  "    igloo: [['note', 1.5, 1.2, 'it is dark in the igloo']],\n"
  "    glacier: [['note', 1.5, 1.2, 'the big ice wall'], ['note', 9.2, 7.2, 'a door, way up there']],\n"),
])
print('ok')
