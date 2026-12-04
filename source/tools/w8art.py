"""Art, sound, notes and card text for the reworked World 8: bath taps and tap water."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

G = __file__.rsplit('/', 2)[0] + '/src/game.js'

TAP = r'''  function drawTap(c, e, frame) {
    // a bath tap: chrome spout and a cross handle, red while it is on (and pouring), blue while it is off
    const on = !!s.taps[e.room], x = e.x, y = e.y, wob = REDUCED ? 0 : Math.sin(frame * 0.3) * 0.4;
    c.save();
    c.fillStyle = '#b9c3cf'; c.strokeStyle = COL.graphite; c.lineWidth = 0.9;
    rrect(c, x + 3, y + 8, 6, 6, 1.5); c.fill(); c.stroke();                       // the stand
    c.beginPath(); c.moveTo(x + 6, y + 9); c.lineTo(x + 6, y + 5); c.quadraticCurveTo(x + 6, y + 3, x + 9, y + 3); c.lineTo(x + 11.5, y + 3); c.lineTo(x + 11.5, y + 5.4);
    c.lineWidth = 2.6; c.strokeStyle = COL.graphite; c.stroke(); c.lineWidth = 1.5; c.strokeStyle = '#dfe6ee'; c.stroke();   // the spout
    c.fillStyle = on ? '#e2554b' : '#3f7be0'; c.strokeStyle = COL.graphite; c.lineWidth = 0.8;
    c.save(); c.translate(x + 6, y + 2.2); c.rotate(on ? Math.PI / 4 : 0);
    c.fillRect(-3.4, -0.9, 6.8, 1.8); c.strokeRect(-3.4, -0.9, 6.8, 1.8); c.fillRect(-0.9, -3.4, 1.8, 6.8); c.strokeRect(-0.9, -3.4, 1.8, 6.8);
    c.restore();
    if (on) { c.strokeStyle = 'rgba(120,190,240,.85)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(x + 11.5 + wob, y + 5.6); c.lineTo(x + 11.5 - wob, y + 13.5); c.stroke(); }
    c.restore();
  }
'''

patch(G, [
 ("  function drawTank(c, e, frame) {\n", TAP + "  function drawTank(c, e, frame) {\n"),
 ("      else if (e.k === 'tank') drawTank(c, e, frame);\n", "      else if (e.k === 'tank') drawTank(c, e, frame);\n      else if (e.k === 'tap') drawTap(c, e, frame);\n"),
 ("    if (world.hasWater === undefined) world.hasWater = world.tiles.indexOf(TL.WATER) >= 0;\n",
  "    if (world.hasWater === undefined) world.hasWater = world.tiles.indexOf(TL.WATER) >= 0 || world.tiles.indexOf(TL.WON) >= 0 || world.tiles.indexOf(TL.WOFF) >= 0;\n"),
 ("      if (tileAt(s, tx, ty) !== TL.WATER) continue;\n      path.rect(tx * T, ty * T, T, T);\n",
  "      if (tileAt(s, tx, ty) !== TL.WATER) {\n"
  "        // tap water that is turned off: faint dots show where it will fill\n"
  "        const b = world.tiles[ty * world.W + tx];\n"
  "        if ((b === TL.WON || b === TL.WOFF) && tileAt(s, tx, ty) === TL.EMPTY) { c.fillStyle = 'rgba(64,146,214,.28)'; for (let dy = 2; dy < T; dy += 5) for (let dx = 2 + (dy % 2) * 2; dx < T; dx += 5) c.fillRect(tx * T + dx, ty * T + dy, 1.2, 1.2); }\n"
  "        continue;\n"
  "      }\n"
  "      path.rect(tx * T, ty * T, T, T);\n"),
 # map: draw taps as small dots
 ("      } else if (e.k === 'tank') {\n        c.fillStyle = '#7fc6ff';",
  "      } else if (e.k === 'tap') {\n        c.fillStyle = s.taps[e.room] ? '#e2554b' : '#3f7be0'; c.beginPath(); c.arc(ex, ey, 0.55, 0, 7); c.fill();\n      } else if (e.k === 'tank') {\n        c.fillStyle = '#7fc6ff';"),
 # sounds and events
 ("      pop() {", "      tapOn() { tone(700, 1100, 0.08, 'square', 0.03); noise(0.45, 0.1, 1400, 0.5, 600); },\n      tapOff() { tone(1000, 600, 0.08, 'square', 0.03); },\n      lift() { tone(300, 700, 0.25, 'sine', 0.05); noise(0.2, 0.08, 900, 0.4, 400); },\n      pop() {"),
 ("      case 'pop': SFX.play('pop');",
  "      case 'tap': SFX.play(e.data.on ? 'tapOn' : 'tapOff'); { const t = world.ents.find(o => o.k === 'tap' && o.id === e.data.id); if (t) burst(t.x + 11, t.y + 8, 6, { cols: ['#9fd3f5', '#ffffff'], kind: 'spark', size: 1.3, sp: 0.8, g: 0.06, life: 18 }); }\n"
  "        if (!tapHinted) { tapHinted = true; toast(e.data.on ? 'You turned a tap on! Every tap in this room turns the same water.' : 'You turned a tap off! Every tap in this room turns the same water.', 3200); } break;\n"
  "      case 'lift': SFX.play('lift'); burst(cx, p.y + p.h, 10, { cols: ['#9fd3f5', '#ffffff'], kind: 'spark', size: 1.5, sp: 1.2, g: 0.05, life: 22 }); break;\n"
  "      case 'pop': SFX.play('pop');"),
 ("popHinted = false, stripHinted = false;", "popHinted = false, stripHinted = false, tapHinted = false;"),
 ("popHinted = false; stripHinted = false; }", "popHinted = false; stripHinted = false; tapHinted = false; }"),
 ("Swim up to the surface and keep holding jump to leap out.'",
  "Swim up to the surface and keep holding jump to leap out. Taps still work, but rising water will not lift you any more: you swim in it.'"),
 # wall notes for the new rooms
 ("    bathmat: [['note', 1.5, 1.9, 'bath time! 12 more scraps'], ['note', 1.5, 2.85, 'and somebody left the tap running'], ['duck', 6.5, 9.4]],\n"
  "    basin: [['note', 10, 1.9, 'the sink is full to the brim'], ['note', 10, 2.85, 'too deep to dive in... for now']],\n"
  "    medicine: [['note', 1.5, 1.9, 'the medicine cabinet'], ['note', 1.5, 7.9, 'brush your teeth!'], ['bubbles', 9, 7.6]],\n"
  "    towels: [['note', 2, 1.9, 'warm fluffy towels'], ['duck', 30, 9.4]],\n"
  "    window: [['note', 10, 1.9, 'a steamy window'], ['smiley', 15, 3.4]],\n"
  "    shower: [['note', 1.4, 0.95, 'drip, drip, drip']],\n"
  "    tub: [['note', 1.5, 1.9, 'the bathtub!'], ['note', 1.5, 2.85, 'dive in and look around'], ['duck', 12, 9.4], ['bubbles', 4, 8]],\n"
  "    drain: [['note', 1.4, 0.95, 'down the drain'], ['bubbles', 12, 8.2]],\n"
  "    pipes: [['note', 1.2, 1.95, 'under the sink'], ['bubbles', 7.5, 8.2]],\n"
  "    hamper: [['note', 1.5, 1.9, 'the laundry hamper'], ['note', 1.5, 2.85, 'phew! socks everywhere']],\n",
  "    bathmat: [['note', 5.5, 1.9, 'bath time! 12 more scraps'], ['note', 5.5, 2.85, 'taps turn the water on and off'], ['duck', 14.5, 9.4]],\n"
  "    basin: [['note', 6, 1.9, 'the sink and the drainpipe'], ['note', 6, 2.85, 'share their taps'], ['bubbles', 11, 8.4]],\n"
  "    medicine: [['note', 9.6, 1.9, 'the medicine cabinet'], ['note', 9.6, 2.85, 'brush your teeth!'], ['bubbles', 12, 7.6]],\n"
  "    towels: [['note', 34, 2.2, 'warm fluffy towels']],\n"
  "    window: [['note', 1.5, 1.4, 'a steamy window'], ['smiley', 4, 2.6]],\n"
  "    shower: [['note', 12.4, 2.4, 'drip, drip, drip'], ['note', 12.4, 3.35, 'swim up the stream?']],\n"
  "    tub: [['note', 1.5, 1.9, 'the bathtub!'], ['note', 1.5, 2.85, 'somebody left a tap at the bottom'], ['duck', 6, 9.4], ['bubbles', 4, 14]],\n"
  "    drain: [['bubbles', 12, 6.2]],\n"
  "    pipes: [['note', 1.2, 2.2, 'under the sink'], ['bubbles', 7.5, 8.2]],\n"
  "    hamper: [['bubbles', 15, 7.2]],\n"),
])
print('ok')
