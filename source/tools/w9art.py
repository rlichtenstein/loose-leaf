"""Art, sound, notes and card text for the reworked World 9: lamps on one circuit, night lights, a pointed
flashlight beam."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

G = __file__.rsplit('/', 2)[0] + '/src/game.js'

LAMP = r'''  function lampLit(e) { return e.night ? !s.lamps : !!s.lamps; }
  function drawLampGlows(c) {
    // the warm circle each lit lamp throws (drawn under the shadows, so it shows where darkness has melted)
    for (const e of world.ents) if (e.k === 'lamp' && lampLit(e)) {
      const cx = e.x + e.w / 2, cy = e.y + e.h / 2, R = PH.LAMP_R * T;
      const g = c.createRadialGradient(cx, cy, 2, cx, cy, R);
      g.addColorStop(0, e.night ? 'rgba(170,200,255,.38)' : 'rgba(255,226,140,.42)'); g.addColorStop(1, 'rgba(255,226,140,0)');
      c.fillStyle = g; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    }
  }
  function drawLamp(c, e, frame) {
    // a little lamp with a pull cord; a night light (J) is a small moon-shaped lamp that glows when the others are off
    const on = lampLit(e), x = e.x, y = e.y, sw = REDUCED ? 0 : Math.sin(frame * 0.06 + e.id) * 0.8;
    c.save(); c.strokeStyle = COL.graphite; c.lineWidth = 0.9;
    if (e.night) {
      c.fillStyle = on ? '#cfe0ff' : '#8d8a9c'; c.beginPath(); c.arc(x + 6, y + 6, 4.6, 0, 7); c.fill(); c.stroke();
      c.fillStyle = on ? '#fffbe6' : '#6f6c7d'; c.beginPath(); c.arc(x + 7.6, y + 4.8, 3.4, 0, 7); c.fill();
      c.fillStyle = '#7a6a55'; c.fillRect(x + 4, y + 10.5, 4, 5); c.strokeRect(x + 4, y + 10.5, 4, 5);
    } else {
      c.fillStyle = '#7a6a55'; c.fillRect(x + 5.2, y + 6, 1.6, 8); c.fillRect(x + 2.5, y + 14, 7, 2);
      c.fillStyle = on ? '#ffe28c' : '#b9ad92';
      c.beginPath(); c.moveTo(x + 2, y + 7); c.lineTo(x + 10, y + 7); c.lineTo(x + 8.4, y + 1); c.lineTo(x + 3.6, y + 1); c.closePath(); c.fill(); c.stroke();
      if (on) { c.fillStyle = '#fff6cf'; c.beginPath(); c.arc(x + 6, y + 7.6, 1.6, 0, 7); c.fill(); }
    }
    // the pull cord
    c.strokeStyle = '#8b7a62'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(x + 9.5, y + 6); c.quadraticCurveTo(x + 10 + sw, y + 9, x + 9.6 + sw, y + 11.5); c.stroke();
    c.fillStyle = '#c99a3c'; c.beginPath(); c.arc(x + 9.6 + sw, y + 12, 1.1, 0, 7); c.fill();
    c.restore();
  }
  function drawBeam(c) {
    // the flashlight's light: a soft cone ahead of you, and a pool below while you shine down
    if (!s.beam || !s.powers.flashlight) return;
    const p = s.p, cx = p.x + p.w / 2, cy = p.y + p.h / 2, f = p.face > 0 ? 1 : -1, L = PH.BEAM_LEN * T + 6;
    c.save();
    const g = c.createLinearGradient(cx, cy, cx + f * L, cy);
    g.addColorStop(0, 'rgba(255,244,190,.34)'); g.addColorStop(1, 'rgba(255,244,190,0)');
    c.fillStyle = g; c.beginPath(); c.moveTo(cx + f * 4, cy - 3); c.lineTo(cx + f * L, cy - 11); c.lineTo(cx + f * L, cy + 9); c.lineTo(cx + f * 4, cy + 3); c.closePath(); c.fill();
    if (s.beam.length > 2) {
      const d = PH.BEAM_DOWN * T, g2 = c.createLinearGradient(cx, p.y + p.h, cx, p.y + p.h + d);
      g2.addColorStop(0, 'rgba(255,244,190,.38)'); g2.addColorStop(1, 'rgba(255,244,190,0)');
      c.fillStyle = g2; c.beginPath(); c.moveTo(cx - 4, p.y + p.h - 2); c.lineTo(cx + 4, p.y + p.h - 2); c.lineTo(cx + 10, p.y + p.h + d); c.lineTo(cx - 10, p.y + p.h + d); c.closePath(); c.fill();
    }
    c.restore();
  }
'''

patch(G, [
 ("  function drawTap(c, e, frame) {\n", LAMP + "  function drawTap(c, e, frame) {\n"),
 # shadow: solid darkness where unlit, a faint ghost where light has melted it
 ("    let a = 0.94;\n    if (s.powers.flashlight) a = clamp((Math.hypot(x + 8 - (p.x + p.w / 2), y + 8 - (p.y + p.h / 2)) - 26) / 70, 0.08, 0.8);\n",
  "    const a = 0.94;\n"),
 ("      else if (code === TL.SHADOW) drawShadow(c, tx, ty, frame);\n",
  "      else if (code === TL.SHADOW) drawShadow(c, tx, ty, frame);\n"
  "      else if (code === TL.EMPTY && world.litOn !== undefined && s.tiles[ty * world.W + tx] === TL.SHADOW) { c.fillStyle = 'rgba(30,22,52,.1)'; c.fillRect(tx * T, ty * T, T, T); c.save(); c.setLineDash([2, 2]); c.strokeStyle = 'rgba(90,70,150,.35)'; c.lineWidth = 0.7; c.strokeRect(tx * T + 0.5, ty * T + 0.5, T - 1, T - 1); c.restore(); } // melted by light\n"),
 ("    if (s.layer === 1 && !world.noAir) { c.fillStyle = 'rgba(212,71,61,.07)'; c.fillRect(camX, camY, VW, VH); }\n",
  "    if (s.layer === 1 && !world.noAir) { c.fillStyle = 'rgba(212,71,61,.07)'; c.fillRect(camX, camY, VW, VH); }\n    if (world.lampN) drawLampGlows(c);\n"),
 ("    if (theme().fireflies && !REDUCED) drawFireflies(c, camX, camY, VW, VH, frame);\n",
  "    drawBeam(c);\n    if (theme().fireflies && !REDUCED) drawFireflies(c, camX, camY, VW, VH, frame);\n"),
 ("      else if (e.k === 'tap') drawTap(c, e, frame);\n", "      else if (e.k === 'tap') drawTap(c, e, frame);\n      else if (e.k === 'lamp') drawLamp(c, e, frame);\n"),
 ("      } else if (e.k === 'tap') {\n",
  "      } else if (e.k === 'lamp') {\n        c.fillStyle = lampLit(e) ? '#f2c230' : '#8d8a9c'; c.beginPath(); c.arc(ex, ey, 0.55, 0, 7); c.fill();\n      } else if (e.k === 'tap') {\n"),
 # sound and a first-time explanation
 ("      tapOn() {", "      lamp() { tone(1400, 900, 0.05, 'square', 0.03); tone(500, 500, 0.06, 'triangle', 0.03); },\n      tapOn() {"),
 ("      case 'tap': SFX.play(",
  "      case 'lamp': SFX.play('lamp'); if (!lampHinted) { lampHinted = true; toast('You pulled a lamp cord! Every lamp in the attic is on one switch: the lamps light up and the night lights go dark (or the other way round). Light melts shadow.', 4200); } break;\n"
  "      case 'tap': SFX.play("),
 ("stripHinted = false, tapHinted = false;", "stripHinted = false, tapHinted = false, lampHinted = false;"),
 ("stripHinted = false; tapHinted = false; }", "stripHinted = false; tapHinted = false; lampHinted = false; }"),
 ("how: 'The attic is full of shadows so thick they are as solid as walls. Your flashlight melts them away, so you can walk, jump and fall right through. Careful: shadow floors melt under your feet too, and some of them hide nails.', kb: 'Nothing to press. It is always on.', touch: 'Nothing to press. It is always on.' },",
  "how: 'The attic is full of shadows so thick they are as solid as walls. Your flashlight melts the shadow you point it at: a few steps ahead of you, whatever you are touching, and the floor below while you hold down. It cannot shine upward, so shadowy ceilings still need a lamp.', kb: 'Always on. Hold ↓ to shine it down.', touch: 'Always on. Hold ↓ to shine it down.' },"),
 # wall notes for the new rooms
 ("    hatch: [['note', 1.5, 1.9, 'the attic! 12 more scraps'], ['note', 1.5, 2.85, 'it is so dark up here'], ['note', 5.2, 7.3, 'shadows everywhere...']],\n"
  "    boxes: [['note', 5.6, 1.2, 'something is hidden in the shadows'], ['web', 19, 1, 30, 1]],\n"
  "    rafters: [['note', 11, 1.9, 'the rafters'], ['note', 30.4, 1.9, 'a wall of shadow,'], ['note', 30.4, 2.85, 'too dark to get through'], ['web', 1, 1, 40, 0]],\n"
  "    trunk: [['note', 6, 1.9, \"grandpa's old trunk\"], ['note', 6, 2.85, 'what could be inside?']],\n"
  "    roundwin: [['note', 1.6, 4.9, 'the round window']],\n"
  "    chimney: [['note', 6.5, 1.9, 'the old chimney'], ['note', 6, 10.95, 'soot melts in the light too'], ['web', 19, 11, 30, 1]],\n"
  "    wardrobe: [['note', 11, 1.2, 'mothballs. phew!']],\n"
  "    cobwebs: [['note', 10.5, 1.2, 'cobweb corner'], ['note', 5.2, 9.2, 'careful...']],\n"
  "    horse: [['note', 7, 1.9, 'giddy up!'], ['rhorse', 15, 6.6]],\n"
  "    oldlamp: [['note', 1.5, 1.2, \"grandpa's reading lamp\"], ['lampG', 9.5, 7.25]],\n",
  "    hatch: [['note', 7.5, 1.2, 'the attic! 12 more scraps'], ['note', 7.5, 7.2, 'light melts shadow']],\n"
  "    boxes: [['note', 5.4, 1.2, 'so many boxes'], ['web', 19, 1, 30, 1]],\n"
  "    rafters: [['note', 22.5, 8.2, 'the rafters'], ['note', 31.2, 1.4, 'too dark to'], ['note', 31.2, 2.35, 'glide through'], ['web', 1, 1, 40, 0]],\n"
  "    trunk: [['note', 1.5, 4.2, \"grandpa's old trunk\"], ['note', 1.5, 5.15, 'lights on, lights off']],\n"
  "    roundwin: [['note', 1.6, 1.4, 'the round window']],\n"
  "    chimney: [['note', 6.5, 13.2, 'the old chimney'], ['note', 1.6, 18.2, 'pull the cord']],\n"
  "    wardrobe: [['note', 6, 8.2, 'mothballs. phew!']],\n"
  "    cobwebs: [['note', 5, 1.4, 'cobweb corner'], ['note', 5, 2.35, 'mind the nails']],\n"
  "    horse: [['note', 5.2, 1.4, 'giddy up!'], ['rhorse', 16, 8.6]],\n"
  "    oldlamp: [['note', 1.5, 1.4, \"grandpa's reading lamp\"], ['note', 1.5, 2.35, 'and his night light']],\n"),
])
print('ok')
