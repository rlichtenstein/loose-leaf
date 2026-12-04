"""Art, sound, notes and card text for the reworked World 12: gravity strips, ceiling aliens, ceiling doors,
upside-down pencil lines."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

G = __file__.rsplit('/', 2)[0] + '/src/game.js'

STRIP = r'''  function drawStrip(c, tx, ty, code, frame) {
    // a gravity strip: a glowing band with chevrons drifting the way gravity will point
    const x = tx * T, y = ty * T, up = code === TL.GUP, rgb = up ? '150,120,255' : '255,150,70';
    const pulse = REDUCED ? 0.5 : 0.5 + 0.5 * Math.sin(frame * 0.07 + tx * 0.6);
    c.save(); c.beginPath(); c.rect(x, y, T, T); c.clip();
    c.fillStyle = `rgba(${rgb},${0.16 + pulse * 0.08})`; c.fillRect(x, y, T, T);
    c.strokeStyle = `rgba(${rgb},.85)`; c.lineWidth = 1.4; c.lineCap = 'round'; c.lineJoin = 'round';
    const ph = REDUCED ? 4 : (frame * 0.5) % 8;
    for (let k = -1; k < 3; k++) {
      const cy = up ? y + 14 - ((k * 8 + ph) % 24) : y + 2 + ((k * 8 + ph) % 24), d = up ? 2.6 : -2.6;
      c.beginPath(); c.moveTo(x + 4, cy + d); c.lineTo(x + 8, cy - d); c.lineTo(x + 12, cy + d); c.stroke();
    }
    c.restore();
    // a bright rim where the strip ends, so the edge of the field reads clearly
    c.fillStyle = `rgba(${rgb},.6)`;
    if (tileAt(s, tx - 1, ty) !== code) c.fillRect(x, y, 1, T);
    if (tileAt(s, tx + 1, ty) !== code) c.fillRect(x + T - 1, y, 1, T);
    if (tileAt(s, tx, ty - 1) !== code) c.fillRect(x, y, T, 1);
    if (tileAt(s, tx, ty + 1) !== code) c.fillRect(x, y + T - 1, T, 1);
  }
'''

patch(G, [
 ("  function drawTank(c, e, frame) {\n", STRIP + "  function drawTank(c, e, frame) {\n"),
 ("      else if (code === TL.FANR || code === TL.FANL) drawFan(c, tx, ty, code, frame);\n",
  "      else if (code === TL.FANR || code === TL.FANL) drawFan(c, tx, ty, code, frame);\n      else if (code === TL.GUP || code === TL.GDN) drawStrip(c, tx, ty, code, frame);\n"),
 ("        else if (code === 18 || code === 19) c.fillStyle = 'rgba(127,198,255,.35)';\n",
  "        else if (code === 18 || code === 19) c.fillStyle = 'rgba(127,198,255,.35)';\n        else if (code === 20) c.fillStyle = 'rgba(150,120,255,.55)';\n        else if (code === 21) c.fillStyle = 'rgba(255,150,70,.55)';\n"),
 # doors hanging from a ceiling are drawn upside down
 ("      else if (e.k === 'door') drawDoor(c, e, !!s.powers.card, frame);\n",
  "      else if (e.k === 'door') { if (e.up) { c.save(); c.translate(0, 2 * e.y + e.h); c.scale(1, -1); } drawDoor(c, e, !!s.powers.card, frame); if (e.up) c.restore(); }\n"),
 # ceiling aliens: the same little alien, upside down
 ("  function drawSpaceEnemy(c, e, frame) {\n",
  "  function drawSpaceEnemy(c, e, frame) {\n    if (e.type === 'crawlC') { c.save(); c.translate(0, 2 * e.y + e.h); c.scale(1, -1); drawSpaceEnemy(c, Object.assign({}, e, { type: 'crawl' }), frame); c.restore(); return; }\n"),
 # upside-down pencil lines: mirrored, so the hatching sits on the ceiling side
 ("      c.save(); c.globalAlpha = a;\n      const r = mulberry(Math.floor(pl.x * 13 + pl.y * 7));\n",
  "      c.save(); c.globalAlpha = a; if (pl.up) { c.translate(0, 2 * pl.y); c.scale(1, -1); }\n      const r = mulberry(Math.floor(pl.x * 13 + pl.y * 7));\n"),
 # strips flip you: sound, sparkle, and a one-time explanation
 ("      case 'gflip': SFX.play('gflip');",
  "      case 'gstrip': SFX.play('gflip'); renderHud(); burst(cx, p.y + p.h / 2, 8, { cols: s.layer ? ['#b08cff', '#d9ccff', '#ffffff'] : ['#ff9a4a', '#ffd2a8', '#ffffff'], kind: 'spark', size: 1.5, sp: 1.1, g: 0, life: 18 });\n"
  "        if (!stripHinted) { stripHinted = true; toast(s.layer ? 'Gravity strip! The arrows point up, so now you fall up. Down arrows flip you back.' : 'Gravity strip! The arrows point down, so you fall down again.', 3200); } break;\n"
  "      case 'gflip': SFX.play('gflip');"),
 ("flipHinted = false, airHinted = false, popHinted = false;", "flipHinted = false, airHinted = false, popHinted = false, stripHinted = false;"),
 ("airHinted = false; popHinted = false; }", "airHinted = false; popHinted = false; stripHinted = false; }"),
 ("chip.hidden = world.noAir ? !s.powers.boots : !s.powers.flip;", "chip.hidden = world.noAir ? !(s.powers.boots || s.layer) : !s.powers.flip;"),
 ("how: 'Out in space, these boots flip gravity! Stand on something and press Flip: you fall up, land on the ceiling and walk around upside down. Press Flip again while standing to fall back down. There is no air up here, so the paper airplane and the balloon will not work.'",
  "how: 'Out in space, these boots flip gravity! Stand on something and press Flip: you fall up, land on the ceiling and walk around upside down. Press Flip again while standing to fall back down. Gravity strips still win: while you are in one, its arrows decide which way is down. There is no air up here, so the paper airplane and the balloon will not work.'"),
 # wall notes for the new rooms
 ("    launchpad: [['note', 1.5, 1.9, 'outer space! the last 12 scraps'], ['note', 1.5, 2.85, 'no air up here, so no gliding']],\n"
  "    craters: [['note', 8, 1.2, 'mind the craters']],\n"
  "    moonbase: [['note', 10, 1.2, 'moon base']],\n"
  "    comet: [['note', 9, 1.2, 'make a wish!'], ['note', 9.4, 7.2, 'space crystals are sharp']],\n"
  "    asteroids: [['note', 12.6, 1.9, 'what are these boots?']],\n"
  "    capsule: [['note', 12.6, 4.9, 'too tall to climb,'], ['note', 12.6, 5.85, 'too far to jump']],\n"
  "    satellite: [['note', 7, 1.2, 'beep... beep...']],\n"
  "    stars: [['note', 7.5, 2.2, 'among the stars'], ['note', 1.5, 18.9, 'the top is a long way up']],\n"
  "    ringplanet: [['note', 1.5, 7.2, 'walk on the ceiling!']],\n"
  "    nebula: [['note', 4, 6.2, 'the floor is all crystals:'], ['note', 4, 7.15, 'try the ceiling']],\n",
  "    launchpad: [['note', 1.5, 6.2, 'outer space! the last 12 scraps'], ['note', 1.5, 7.15, 'no air up here, so no gliding'], ['note', 12.5, 2.2, 'too tall and too shiny'], ['note', 12.5, 3.15, 'to climb']],\n"
  "    craters: [['note', 2, 4.2, 'a field of space crystals'], ['note', 11, 6.2, 'step into'], ['note', 11, 7.15, 'the arrows']],\n"
  "    moonbase: [['note', 14.2, 3.2, 'moon base'], ['note', 1.5, 1.3, 'only violet'], ['note', 1.5, 2.25, 'gets in here']],\n"
  "    comet: [['note', 6, 3.2, 'a secret room!']],\n"
  "    asteroids: [['note', 6, 5.2, 'orange rocks are not there'], ['note', 6, 6.15, 'for orange doodles']],\n"
  "    capsule: [['note', 1.5, 2.2, 'the space capsule'], ['note', 1.5, 3.15, 'arrows point up']],\n"
  "    satellite: [['note', 1.5, 5.2, 'beep... beep...'], ['note', 14.2, 5.2, 'mind the gap'], ['note', 14.2, 6.15, 'upside down']],\n"
  "    stars: [['note', 5.5, 20.2, 'a long way up...']],\n"
  "    ringplanet: [['note', 1.6, 4.2, 'round and round'], ['note', 1.6, 5.15, '(well, up and down)']],\n"
  "    nebula: [['note', 13.2, 5.2, 'an orange bridge'], ['note', 27.2, 8.2, 'these arrows push you back down']],\n"),
])
print('ok')
