"""Secret scraps: after you beat the game, every world hides one more scrap ($) that you could not reach the first time
through.  The twelve of them make a thirteenth drawing (every picture on the fridge, with the doodle on top), and
finding them all shows the true ending."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch

ROOT = __file__.rsplit('/', 2)[0]
CORE, GAME, REACH = ROOT + '/src/core.js', ROOT + '/src/game.js', ROOT + '/test/reach.js'
if "k: 'secret'" in open(CORE).read():
    print('already applied'); sys.exit(0)

patch(CORE, [
    ("        else if (c === '*') ents.push({ k: 'scrap', id: scrapN++, x: px + 2, y: py + 2, w: 12, h: 12, room: ri });\n",
     "        else if (c === '*') ents.push({ k: 'scrap', id: scrapN++, x: px + 2, y: py + 2, w: 12, h: 12, room: ri });\n"
     "        else if (c === '$') ents.push({ k: 'secret', x: px + 1, y: py + 1, w: 14, h: 14, room: ri }); // only there once the game is beaten\n"),
    ("    } else if (e.k === 'power' && !s.powers[e.pw]) {",
     "    } else if (e.k === 'secret' && s.secretsOn && !s.got.has('z')) {\n"
     "      s.got.add('z'); ev(s, 'secret');\n"
     "    } else if (e.k === 'power' && !s.powers[e.pw]) {"),
    ("lamps: 0, beam: null, thaw: 0,\n", "lamps: 0, beam: null, thaw: 0, secretsOn: false,\n"),
])

PIC13 = r'''  function paintPicture13(c) {
    // the very last drawing: every picture you put back together, stuck on the fridge, and the doodle sitting on top
    const W = PIC.W, H = PIC.H;
    c.fillStyle = '#f6e7b8'; c.fillRect(0, 0, W, H);
    c.strokeStyle = 'rgba(206,172,104,.32)'; c.lineWidth = 0.7;
    for (let x = 5; x < W; x += 11) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, H); c.stroke(); }
    c.fillStyle = '#d6b98a'; c.fillRect(0, 140, W, 10); c.strokeStyle = COL.graphite; c.lineWidth = 0.9; c.beginPath(); c.moveTo(0, 140); c.lineTo(W, 140); c.stroke();
    const fx = 34, fy = 22, fw = 172, fh = 120;
    c.fillStyle = '#ffffff'; rrect(c, fx, fy, fw, fh, 8); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 1.4; c.stroke();
    c.lineWidth = 1; c.beginPath(); c.moveTo(fx + 1, fy + 33); c.lineTo(fx + fw - 1, fy + 33); c.stroke();
    c.fillStyle = '#c9ced8'; c.fillRect(fx + fw - 9, fy + 9, 3, 16); c.fillRect(fx + fw - 9, fy + 42, 3, 24);
    c.strokeStyle = COL.graphite; c.lineWidth = 0.7; c.strokeRect(fx + fw - 9, fy + 9, 3, 16); c.strokeRect(fx + fw - 9, fy + 42, 3, 24);
    const mags = ['#e2554b', '#3f7be0', '#4bb36a', '#f2c230', '#9b6ef0', '#ff8cc6'];
    for (let i = 0; i < 12; i++) {
      const col = i % 4, row = Math.floor(i / 4), w = 34, h = 22;
      const x = fx + 9 + col * 38 + w / 2, y = fy + 5 + (row ? 31 + (row - 1) * 28 : 0) + h / 2;
      c.save(); c.translate(x, y); c.rotate((((i * 5) % 7) - 3) * 0.03);
      c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(-w / 2 + 1.2, -h / 2 + 1.4, w, h);
      c.fillStyle = '#fffdf6'; c.fillRect(-w / 2, -h / 2, w, h);
      c.drawImage(picture(i), -w / 2 + 1.3, -h / 2 + 1.3, w - 2.6, h - 2.6);
      c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.strokeRect(-w / 2, -h / 2, w, h);
      c.fillStyle = mags[i % mags.length]; c.beginPath(); c.arc(0, -h / 2, 2.4, 0, 7); c.fill(); c.lineWidth = 0.6; c.stroke();
      c.restore();
    }
    // a crayon note at the bottom of the fridge
    c.save(); c.translate(fx + 20, fy + 100); c.rotate(-0.04);
    c.fillStyle = '#fff6a8'; c.fillRect(0, 0, 70, 15); c.strokeStyle = COL.graphite; c.lineWidth = 0.6; c.strokeRect(0, 0, 70, 15);
    c.fillStyle = '#3566cf'; c.font = 'bold 7px Kalam, cursive'; c.textBaseline = 'middle'; c.fillText('ALL BACK TOGETHER!', 4, 8);
    c.restore();
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(130, 126); c.bezierCurveTo(118, 117, 121, 107, 127, 109); c.bezierCurveTo(129, 109.5, 130, 111, 130, 113); c.bezierCurveTo(130, 111, 131, 109.5, 133, 109); c.bezierCurveTo(139, 107, 142, 117, 130, 126); c.fill();
    // the doodle on top of the fridge, waving
    const dx = 150, dy = 8;
    c.fillStyle = COL.hilite; c.fillRect(dx, dy, 13, 14); c.strokeStyle = COL.graphite; c.lineWidth = 1.2; c.strokeRect(dx + 0.6, dy + 0.6, 11.8, 12.8);
    c.fillStyle = COL.graphite; c.fillRect(dx + 3.5, dy + 4, 1.5, 2.2); c.fillRect(dx + 8, dy + 4, 1.5, 2.2);
    c.lineWidth = 0.9; c.beginPath(); c.arc(dx + 6.5, dy + 8, 2.4, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.beginPath(); c.moveTo(dx + 13, dy + 5); c.lineTo(dx + 18, dy - 1); c.stroke();
    c.beginPath(); c.moveTo(dx, dy + 6); c.lineTo(dx - 4, dy + 10); c.stroke();
    // signature heart
    c.fillStyle = COL.red; c.beginPath(); c.moveTo(231, 146); c.bezierCurveTo(224, 141, 226, 136, 229, 137); c.bezierCurveTo(230, 137, 231, 138, 231, 139); c.bezierCurveTo(231, 138, 232, 137, 233, 137); c.bezierCurveTo(236, 136, 238, 141, 231, 146); c.fill();
  }
'''

SECRET_DRAW = r'''  function drawSecret(c, e, frame) {
    // a secret scrap: gold edges, a rainbow shimmer, and a piece of the very last drawing on it
    const bb = PIECES[12].boxes[PIECE_OFS[12][wi]], pic = picture(12), t = frame * 0.05;
    c.save(); c.translate(e.x + 7, e.y + 7);
    const glow = 0.5 + 0.5 * Math.sin(t * 1.7), hue = (frame * 2) % 360;
    c.fillStyle = `hsla(${hue},90%,66%,${0.28 + glow * 0.22})`; c.beginPath(); c.arc(0, 0, 11.5, 0, 7); c.fill();
    c.rotate(Math.sin(t) * 0.14);
    c.fillStyle = '#fffdf8'; c.fillRect(-6.5, -6.5, 13, 13);
    c.save(); c.beginPath(); c.rect(-6.5, -6.5, 13, 13); c.clip(); c.drawImage(pic, bb[0] * 3, bb[1] * 3, bb[2] * 3, bb[3] * 3, -5.5, -5.5, 11, 11); c.restore();
    c.strokeStyle = '#d9a514'; c.lineWidth = 1.8; c.strokeRect(-6.5, -6.5, 13, 13);
    for (let k = 0; k < 3; k++) { const a = t * 2 + k * 2.1, r = 9.5; c.fillStyle = '#ffffff'; c.beginPath(); c.arc(Math.cos(a) * r, Math.sin(a) * r, 1.1, 0, 7); c.fill(); }
    c.restore();
  }
'''

patch(GAME, [
    # the 13th picture: its painter, its puzzle cuts, and which world's secret fills which piece
    ("  const PAINTERS = [paintPicture, ", PIC13 + "  const PAINTERS = [paintPicture, "),
    ("paintPicture10, paintPicture11, paintPicture12];", "paintPicture10, paintPicture11, paintPicture12, paintPicture13];"),
    ("[6, 1, 9, 3, 11, 5, 0, 8, 2, 10, 4, 7]]; // scrap id -> piece of each world's picture",
     "[6, 1, 9, 3, 11, 5, 0, 8, 2, 10, 4, 7], [4, 9, 1, 6, 11, 2, 7, 0, 10, 5, 3, 8]]; // scrap id -> piece of each world's picture (the 13th: world -> piece)"),
    ("  const piecePath = (i, w) =>", "  PIECES.push(buildPieces(1313)); // the very last drawing\n  const piecePath = (i, w) =>"),
    ("  function drawBook(c, e, active, frame) {", SECRET_DRAW + "  function drawBook(c, e, active, frame) {"),
    ("      if (e.k === 'scrap' && !s.got.has('s' + e.id)) drawScrapItem(c, e, frame);\n",
     "      if (e.k === 'scrap' && !s.got.has('s' + e.id)) drawScrapItem(c, e, frame);\n      else if (e.k === 'secret' && s.secretsOn && !s.got.has('z')) drawSecret(c, e, frame);\n"),
    ("      } else if (e.k === 'power' && !s.powers[e.pw]) {\n        c.fillStyle = 'rgba(255,225,74,.85)'; c.beginPath(); c.arc(ex, ey, 1.5, 0, 7); c.fill();",
     "      } else if (e.k === 'secret' && s.secretsOn && !s.got.has('z')) {\n"
     "        c.fillStyle = 'rgba(255,190,40,.95)'; c.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? 0.75 : 1.8; c.lineTo(ex + Math.cos(a) * r, ey + Math.sin(a) * r); } c.closePath(); c.fill(); c.strokeStyle = COL.graphite; c.lineWidth = 0.15; c.stroke();\n"
     "      } else if (e.k === 'power' && !s.powers[e.pw]) {\n        c.fillStyle = 'rgba(255,225,74,.85)'; c.beginPath(); c.arc(ex, ey, 1.5, 0, 7); c.fill();"),
    ("      case 'win': Music.stop();",
     "      case 'secret': {\n"
     "        SFX.play('secret'); burst(cx, p.y + 6, 30, { cols: ['#ffd23f', '#fff', '#ff8cc6', '#7bd3ff'], kind: 'spark', size: 2.6, sp: 2.2, g: 0.02, life: 44 });\n"
     "        saveGame(); const n = secretCount(); secretToast(n);\n"
     "        if (n >= BUILT.length) setTimeout(() => { if (screen === 'play') openTrueEnd(); }, 2200);\n"
     "        hudKey = ''; renderHud(); break;\n"
     "      }\n"
     "      case 'win': Music.stop();"),
    ("      win() {", "      secret() { [784, 988, 1175, 1568, 1976, 2349].forEach((f, i) => tone(f, 0, 0.22, 'triangle', 0.08, i * 0.06)); },\n      win() {"),
    ("    const key = [p.hp, n, s.room, s.layer,", "    const key = [p.hp, n, s.secretsOn && s.got.has('z'), s.room, s.layer,"),
    ("    $('scrapTxt').textContent = `${n} / ${world.scrapN}`;",
     "    $('scrapTxt').textContent = `${n} / ${world.scrapN}` + (s.secretsOn ? (s.got.has('z') ? ' \\u2605' : ' \\u2606') : '');\n"
     "    $('scrapTxt').title = s.secretsOn ? (s.got.has('z') ? 'You found this world\\'s secret scrap' : 'This world is hiding a secret scrap') : '';"),
    # helpers: has the game been beaten, how many secrets so far, which pieces of the last drawing they fill
    ("  const hasProgress = (ws) =>",
     "  // the game is beaten once the last world is finished: then every world shows its secret scrap\n"
     "  const beaten = () => !!(game.worlds[TOOLS_BY_WORLD.length - 1] && game.worlds[TOOLS_BY_WORLD.length - 1].done);\n"
     "  const hasSecret = (w) => (s && s.world === BUILT[w]) ? s.got.has('z') : !!(game.worlds[w] && game.worlds[w].got && game.worlds[w].got.includes('z'));\n"
     "  const secretCount = () => BUILT.reduce((n, _, w) => n + (hasSecret(w) ? 1 : 0), 0);\n"
     "  function secretPieces() { const g = new Set(); BUILT.forEach((_, w) => { if (hasSecret(w)) g.add(PIECE_OFS[12][w]); }); return g; }\n"
     "  function secretToast(n) {\n"
     "    const c = document.createElement('canvas'); c.width = 124; c.height = 78;\n"
     "    drawPuzzle(c.getContext('2d'), 0, 0, 124, 78, secretPieces(), PIECE_OFS[12][wi], 12);\n"
     "    toast(n >= BUILT.length ? 'The last secret scrap!' : `Secret scrap! ${n} of ${BUILT.length} for the very last drawing`, 3200, c);\n"
     "  }\n"
     "  const hasProgress = (ws) =>"),
    ("    s = newState(world, game.worlds[w], powersFor(w));\n    seenRooms.clear();",
     "    s = newState(world, game.worlds[w], powersFor(w)); s.secretsOn = beaten();\n    seenRooms.clear();"),
    # the first ending says there is more to find
    ("      ? 'Every scrap from every world is back where it belongs. The doodle can finally take a rest.'",
     "      ? 'Every scrap from every world is back where it belongs. The doodle can finally take a rest.' + (secretCount() < BUILT.length ? ' Or can it? Now that you have every tool, each world is hiding one secret scrap you could not reach before. Find all twelve for one last drawing.' : '')"),
    # the gallery of every drawing, shared by both endings
    ("    const gal = $('endGallery'); gal.hidden = !final; gal.innerHTML = '';\n    if (final) BUILT.forEach((bw, w) => {",
     "    fillGallery(final);\n"
     "    const secs = Math.round(s.time / 60), mm = Math.floor(secs / 60), ss = String(secs % 60).padStart(2, '0');\n"
     "    $('stats').innerHTML = `<span>Time: <b>${mm}:${ss}</b></span><span>Crumpled: <b>${s.deaths}</b> ${s.deaths === 1 ? 'time' : 'times'}</span><span>Scraps: <b>${world.scrapN} / ${world.scrapN}</b></span>`;\n"
     "    $('btnNext').hidden = last; $('btnAgain').hidden = false; $('btnAgain').classList.toggle('primary', final);\n"
     "    $('sheetEnd').hidden = false;\n"
     "    Music.want('finale');\n"
     "    setTimeout(() => (final ? $('btnAgain') : last ? $('btnLook') : $('btnNext')).focus(), 30);\n"
     "  }\n"
     "  function fillGallery(show) {\n"
     "    const gal = $('endGallery'); gal.hidden = !show; gal.innerHTML = '';\n"
     "    if (show) BUILT.forEach((bw, w) => {"),
    ("      gal.appendChild(cv2);\n    });\n    const secs = Math.round(s.time / 60), mm = Math.floor(secs / 60), ss = String(secs % 60).padStart(2, '0');\n"
     "    $('stats').innerHTML = `<span>Time: <b>${mm}:${ss}</b></span><span>Crumpled: <b>${s.deaths}</b> ${s.deaths === 1 ? 'time' : 'times'}</span><span>Scraps: <b>${world.scrapN} / ${world.scrapN}</b></span>`;\n"
     "    $('btnNext').hidden = last; $('btnAgain').hidden = false; $('btnAgain').classList.toggle('primary', final);\n"
     "    $('sheetEnd').hidden = false;\n"
     "    Music.want('finale');\n"
     "    setTimeout(() => (final ? $('btnAgain') : last ? $('btnLook') : $('btnNext')).focus(), 30);\n"
     "  }\n",
     "      gal.appendChild(cv2);\n    });\n"
     "  }\n"
     "  // the true ending: all twelve secret scraps make one more drawing\n"
     "  function openTrueEnd() {\n"
     "    screen = 'end'; saveGame();\n"
     "    $('endTitle').textContent = 'The very last drawing.';\n"
     "    $('endLede').textContent = 'All twelve secret scraps fit together into one more drawing: every picture you put back together, up on the fridge, with the doodle sitting right on top. The doodle is home. Thank you for playing Loose Leaf!';\n"
     "    const ep = $('endPic'), c = ep.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0);\n"
     "    drawPuzzle(c, 0, 0, ep.width, ep.height, secretPieces(), undefined, 12);\n"
     "    fillGallery(true);\n"
     "    $('stats').innerHTML = `<span>Secret scraps: <b>${secretCount()} / ${BUILT.length}</b></span><span>Drawings: <b>13 / 13</b></span>`;\n"
     "    $('btnNext').hidden = true; $('btnAgain').hidden = false; $('btnAgain').classList.add('primary');\n"
     "    $('sheetEnd').hidden = false;\n"
     "    Music.want('finale');\n"
     "    setTimeout(() => $('btnAgain').focus(), 30);\n"
     "  }\n"),
    # the title page shows the last drawing once the game is beaten
    ("    const tp = $('titlePic'), c = tp.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0);\n"
     "    drawPuzzle(c, 0, 0, tp.width, tp.height, gotPieces(ghost, cur), undefined, cur);\n"
     "    const n = ghost ? scrapCount(ghost) : 0;\n"
     "    $('titlePicNote').textContent = (unlocked(1) ? WL[cur].name + ': ' : '') + (n ? `${n} of ${BUILT[cur].scrapN} scraps found` : 'your drawing, waiting for its scraps');\n",
     "    const tp = $('titlePic'), c = tp.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0);\n"
     "    const n = ghost ? scrapCount(ghost) : 0;\n"
     "    if (beaten()) {\n"
     "      const sn = secretCount();\n"
     "      drawPuzzle(c, 0, 0, tp.width, tp.height, secretPieces(), undefined, 12);\n"
     "      $('titlePicNote').textContent = sn >= BUILT.length ? 'The very last drawing: complete!' : `The very last drawing: ${sn} of ${BUILT.length} secret scraps found`;\n"
     "    } else {\n"
     "      drawPuzzle(c, 0, 0, tp.width, tp.height, gotPieces(ghost, cur), undefined, cur);\n"
     "      $('titlePicNote').textContent = (unlocked(1) ? WL[cur].name + ': ' : '') + (n ? `${n} of ${BUILT[cur].scrapN} scraps found` : 'your drawing, waiting for its scraps');\n"
     "    }\n"),
])

patch(REACH, [
    ("const ITEMS = world.ents.filter(e => e.k === 'scrap' || e.k === 'power' || e.k === 'book');\n"
     "const itemName = e => e.k === 'scrap' ? 's' + e.id : e.k === 'power' ? e.pw : 'k' + e.id;",
     "const ITEMS = world.ents.filter(e => e.k === 'scrap' || e.k === 'power' || e.k === 'book' || e.k === 'secret');\n"
     "const itemName = e => e.k === 'scrap' ? 's' + e.id : e.k === 'power' ? e.pw : e.k === 'secret' ? 'z' : 'k' + e.id;"),
])
print('ok')
