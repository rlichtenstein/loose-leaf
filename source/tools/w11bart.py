"""Art, sound and notes for the reworked World 11 gadgets: helium tanks, party fans, pushpins, popping."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
G = ROOT + '/src/game.js'
CORE = ROOT + '/src/core.js'

FUNCS = r'''  function drawTank(c, e, frame) {
    // a helium tank: grab it in midair to fill your balloon; it hisses back to full after a moment
    const t = s.tankT[e.id] || 0, x = e.x, y = e.y, full = t <= 0;
    c.save();
    if (full && s.powers.balloon) { const g = 0.5 + 0.5 * Math.sin(frame * 0.09 + e.id); c.fillStyle = `rgba(127,198,255,${0.18 + g * 0.18})`; c.beginPath(); c.arc(x + 6, y + 7, 10, 0, 7); c.fill(); }
    c.globalAlpha = full ? 1 : 0.45;
    c.fillStyle = '#d4dbe8'; rrect(c, x + 1.5, y + 3, 9, 11, 3); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.9; c.stroke();
    c.fillStyle = '#ff8cc6'; c.fillRect(x + 1.5, y + 7, 9, 2.4);
    c.fillStyle = '#8a909c'; c.fillRect(x + 4.5, y, 3, 3.2); c.strokeRect(x + 4.5, y, 3, 3.2);
    c.globalAlpha = 1;
    if (!full) { c.strokeStyle = '#7fc6ff'; c.lineWidth = 1.2; c.beginPath(); c.arc(x + 6, y + 8.5, 7.5, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - t / PH.TANK_T)); c.stroke(); }
    c.restore();
  }
  function drawFan(c, tx, ty, code, frame) {
    // a stream of air from a party fan: it blows you sideways while you are in the air
    const x = tx * T, y = ty * T, dir = code === TL.FANR ? 1 : -1;
    c.save(); c.beginPath(); c.rect(x, y, T, T); c.clip();
    c.fillStyle = 'rgba(127,198,255,.09)'; c.fillRect(x, y, T, T);
    c.strokeStyle = 'rgba(80,140,215,.5)'; c.lineWidth = 1;
    for (let k = 0; k < 2; k++) {
      const ph = (((REDUCED ? 0 : frame * 2.2 * dir) + tx * 16 + k * 9 + ty * 7) % 32 + 32) % 32;
      const sx = x + (dir > 0 ? ph - 8 : 24 - ph), sy = y + 4 + k * 8;
      c.beginPath(); c.moveTo(sx, sy); c.lineTo(sx + 7 * dir, sy); c.stroke();
    }
    c.restore();
    if (tileAt(s, tx - dir, ty) !== code) {
      // the fan itself, on the wall it blows from
      const fx = dir > 0 ? x + 3 : x + T - 3, fy = y + 8, a = REDUCED ? 0 : frame * 0.4;
      c.fillStyle = '#ff9fcf'; c.strokeStyle = COL.graphite; c.lineWidth = 0.7;
      for (let i = 0; i < 3; i++) { const b = a + i * 2.094; c.beginPath(); c.ellipse(fx, fy + Math.sin(b) * 3.6, 1.3, 2.6, 0, 0, 7); c.fill(); c.stroke(); }
      c.fillStyle = '#ffd54a'; c.beginPath(); c.arc(fx, fy, 1.4, 0, 7); c.fill(); c.stroke();
    }
  }
  function pins(c, x, y, tx) {
    // pushpins stuck in the ceiling, points down: exactly the top part of the tile hurts (and pops balloons)
    for (let i = 0; i < 2; i++) {
      const px = x + 4.5 + i * 7, col = ['#e2554b', '#3f7be0', '#4bb36a', '#f2c230'][(tx + i) % 4];
      c.strokeStyle = '#7d838f'; c.lineWidth = 1.1; c.beginPath(); c.moveTo(px, y + 3.5); c.lineTo(px, y + 7); c.stroke();
      c.fillStyle = col; c.beginPath(); c.moveTo(px - 3.4, y); c.lineTo(px + 3.4, y); c.lineTo(px + 2.2, y + 2); c.lineTo(px + 2.6, y + 3.6); c.lineTo(px - 2.6, y + 3.6); c.lineTo(px - 2.2, y + 2); c.closePath(); c.fill();
      c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.stroke();
    }
  }
'''

patch(CORE, [
 ("  if (p.float && (overlapsCode(s, p.x + p.w / 2 - 5, p.y - 17, 10, 14, TL.SPIKEDN) || overlapsCode(s, p.x + p.w / 2 - 5, p.y - 17, 10, 14, TL.SPIKE))) { p.float = false; p.air = 0; popped = true; ev(s, 'pop'); }\n",
  "  if (p.float && sharpHit(s, { x: p.x + p.w / 2 - 5, y: p.y - 17, w: 10, h: 14 })) { p.float = false; p.air = 0; popped = true; ev(s, 'pop'); }\n"),
 ("function spikeBoxDn(tx, ty) {", "/* does a box touch the sharp part of any spikes or pins? (used for popping the balloon) */\n"
  "function sharpHit(s, b) {\n"
  "  for (let ty = Math.floor(b.y / T); ty <= Math.floor((b.y + b.h - 0.001) / T); ty++) for (let tx = Math.floor(b.x / T); tx <= Math.floor((b.x + b.w - 0.001) / T); tx++) {\n"
  "    const c = tileAt(s, tx, ty);\n"
  "    if ((c === TL.SPIKE && hit(b, spikeBox(tx, ty))) || (c === TL.SPIKEDN && hit(b, spikeBoxDn(tx, ty)))) return true;\n"
  "  }\n"
  "  return false;\n"
  "}\nfunction spikeBoxDn(tx, ty) {"),
])

patch(G, [
 ("  function drawConfetti(c, camX, camY, VW, VH, frame) {\n", FUNCS + "  function drawConfetti(c, camX, camY, VW, VH, frame) {\n"),
 ("      else if (e.k === 'door') drawDoor(c, e, !!s.powers.card, frame);\n",
  "      else if (e.k === 'door') drawDoor(c, e, !!s.powers.card, frame);\n      else if (e.k === 'tank') drawTank(c, e, frame);\n"),
 ("      else if (code === TL.SHADOW) drawShadow(c, tx, ty, frame);\n",
  "      else if (code === TL.SHADOW) drawShadow(c, tx, ty, frame);\n      else if (code === TL.FANR || code === TL.FANL) drawFan(c, tx, ty, code, frame);\n"),
 ("      c.save(); c.translate(0, 2 * y + T); c.scale(1, -1); crystals(c, x, y, tx); c.restore();\n",
  "      if (theme().spikes === 'candles') { pins(c, x, y, tx); continue; }\n      c.save(); c.translate(0, 2 * y + T); c.scale(1, -1); crystals(c, x, y, tx); c.restore();\n"),
 ("      } else if (e.k === 'bolt') {\n        c.fillStyle = '#8a909c';",
  "      } else if (e.k === 'tank') {\n        c.fillStyle = '#7fc6ff'; c.beginPath(); c.arc(ex, ey, 0.5, 0, 7); c.fill();\n      } else if (e.k === 'bolt') {\n        c.fillStyle = '#8a909c';"),
 ("        else if (code === 17) { c.fillStyle = COL.spike; c.fillRect(tx, ty, 1, 0.55); continue; }\n",
  "        else if (code === 17) { c.fillStyle = COL.spike; c.fillRect(tx, ty, 1, 0.55); continue; }\n        else if (code === 18 || code === 19) c.fillStyle = 'rgba(127,198,255,.35)';\n"),
 ("    if (s.powers.balloon && (theme().confetti || p.float)) {\n", "    if (s.powers.balloon && p.air > 0 && (theme().confetti || p.float)) {\n"),
 ("      deflate() {", "      pop() { noise(0.09, 0.5, 2600, 1, 700); tone(900, 180, 0.09, 'square', 0.04); },\n      tank() { noise(0.35, 0.12, 3200, 0.6, 1800); tone(480, 920, 0.22, 'sine', 0.045); },\n      deflate() {"),
 ("      case 'deflate':",
  "      case 'pop': SFX.play('pop'); burst(cx, p.y - 10, 14, { cols: ['#e2554b', '#ffd54a', '#3f7be0', '#ffffff'], kind: 'spark', size: 1.6, sp: 1.6, g: 0.05, life: 24 }); if (!popHinted) { popHinted = true; toast('Pop! Pins burst your balloon. Land on solid ground to get it back.', 2800); } break;\n"
  "      case 'tank': SFX.play('tank'); burst(cx, p.y - 8, 10, { cols: ['#7fc6ff', '#ffffff', '#ff8cc6'], kind: 'spark', size: 1.4, sp: 1.1, g: -0.02, life: 22 }); break;\n"
  "      case 'deflate':"),
 ("iceHinted = false, flipHinted = false, airHinted = false;", "iceHinted = false, flipHinted = false, airHinted = false, popHinted = false;"),
 ("flipHinted = false; airHinted = false; }", "flipHinted = false; airHinted = false; popHinted = false; }"),
 ("Land on solid ground and it fills right back up. Let go to drop, or keep holding after it runs out to glide.'",
  "Land on solid ground and it fills right back up, or grab a helium tank in midair. Party fans blow you sideways, and pins pop it! Let go to drop, or keep holding after it runs out to glide.'"),
 # wall notes for the new rooms
 ("    partyhall: [['note', 1.5, 1.9, 'a birthday party! 12 more scraps'], ['note', 1.5, 2.85, 'and cake!'], ['gift', 11, 9.35]],\n"
  "    presents: [['note', 8, 1.2, 'so many presents!']],\n"
  "    cake: [['note', 10, 1.2, 'happy birthday!']],\n"
  "    games: [['note', 9, 1.2, 'pin the tail on the donkey'], ['note', 9.6, 7.2, 'careful, hot candles!']],\n"
  "    balloons: [['note', 12.6, 1.9, 'a balloon!']],\n"
  "    pinata: [['note', 12.6, 4.9, 'too tall and too shiny'], ['note', 12.6, 5.85, 'to climb'], ['pinata', 16, 7.2]],\n"
  "    streamers: [['note', 7, 1.2, 'streamers everywhere']],\n"
  "    curtains: [['note', 6.5, 1.2, 'the tall window'], ['note', 1.5, 18.9, 'way up there...']],\n"
  "    lights: [['note', 6.6, 5.2, 'float up to the lights']],\n"
  "    ceiling: [['note', 8, 1.2, 'up by the ceiling!'], ['note', 22.4, 8.2, 'balloons always end up here']],\n",
  "    partyhall: [['note', 1.5, 1.2, 'a birthday party! 12 more scraps'], ['note', 5.4, 3.9, 'erase the scribbles'], ['gift', 9.2, 9.35]],\n"
  "    presents: [['note', 1.5, 1.2, 'so many presents!'], ['note', 1.4, 6.2, 'something behind that?']],\n"
  "    cake: [['note', 5.6, 1.2, 'happy birthday!'], ['note', 5.6, 5.2, 'how do you get in there?']],\n"
  "    games: [['note', 1.4, 1.2, 'party games'], ['note', 12, 7.2, 'hot candles!']],\n"
  "    balloons: [['note', 8.5, 4.2, 'a balloon!'], ['note', 8.5, 5.15, 'hold jump in the air to float']],\n"
  "    pinata: [['note', 12.6, 4.9, 'too tall and too shiny'], ['note', 12.6, 5.85, 'to climb'], ['pinata', 16, 7.2]],\n"
  "    streamers: [['note', 7, 1.2, 'streamers everywhere']],\n"
  "    curtains: [['note', 5, 1.2, 'the tall window'], ['note', 6.6, 18.2, 'orange paint opens this'], ['note', 9.4, 19.9, 'way up there...']],\n"
  "    lights: [['note', 1.4, 6.2, 'catch a tank!']],\n"
  "    ceiling: [['note', 25.6, 2.2, 'up by the ceiling!'], ['note', 25.6, 3.2, 'pins pop balloons']],\n"),
])
print('ok')
