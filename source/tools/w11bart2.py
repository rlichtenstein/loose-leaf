import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from rooms import patch
G = __file__.rsplit('/', 2)[0] + '/src/game.js'
patch(G, [
 ("      if (!dark) for (let gx = x; gx < x + w - 10; gx += 80) {", "      if (!dark && st !== 'ceiling') for (let gx = x; gx < x + w - 10; gx += 80) {"),
 ("    c.fillStyle = 'rgba(127,198,255,.09)'; c.fillRect(x, y, T, T);\n    c.strokeStyle = 'rgba(80,140,215,.5)'; c.lineWidth = 1;",
  "    c.fillStyle = 'rgba(127,198,255,.13)'; c.fillRect(x, y, T, T);\n    c.strokeStyle = 'rgba(110,180,250,.85)'; c.lineWidth = 1.3; c.lineCap = 'round';"),
 ("      const fx = dir > 0 ? x + 3 : x + T - 3, fy = y + 8, a = REDUCED ? 0 : frame * 0.4;\n"
  "      c.fillStyle = '#ff9fcf'; c.strokeStyle = COL.graphite; c.lineWidth = 0.7;\n"
  "      for (let i = 0; i < 3; i++) { const b = a + i * 2.094; c.beginPath(); c.ellipse(fx, fy + Math.sin(b) * 3.6, 1.3, 2.6, 0, 0, 7); c.fill(); c.stroke(); }\n"
  "      c.fillStyle = '#ffd54a'; c.beginPath(); c.arc(fx, fy, 1.4, 0, 7); c.fill(); c.stroke();\n",
  "      const fx = dir > 0 ? x + 4 : x + T - 4, fy = y + 8, a = REDUCED ? 0 : frame * 0.35 * dir;\n"
  "      c.fillStyle = '#fff4fa'; c.strokeStyle = COL.graphite; c.lineWidth = 0.9; c.beginPath(); c.arc(fx, fy, 6.2, 0, 7); c.fill(); c.stroke();\n"
  "      c.fillStyle = '#ff8cc6';\n"
  "      for (let i = 0; i < 3; i++) { const b = a + i * 2.094; c.beginPath(); c.moveTo(fx, fy); c.arc(fx, fy, 5.2, b, b + 0.9); c.closePath(); c.fill(); }\n"
  "      c.fillStyle = '#ffd54a'; c.beginPath(); c.arc(fx, fy, 1.5, 0, 7); c.fill(); c.lineWidth = 0.6; c.stroke();\n"),
 ("['note', 1.5, 1.2, 'a birthday party! 12 more scraps']", "['note', 1.5, 2.1, 'a birthday party! 12 more scraps']"),
 ("['note', 1.5, 1.2, 'so many presents!']", "['note', 1.5, 2.1, 'so many presents!']"),
 ("['note', 5.6, 1.2, 'happy birthday!']", "['note', 9.3, 2.3, 'happy birthday!']"),
 ("['note', 1.4, 1.2, 'party games']", "['note', 1.4, 2.3, 'party games']"),
 ("streamers: [['note', 7, 1.2, 'streamers everywhere']]", "streamers: [['note', 7, 2.3, 'streamers everywhere']]"),
 ("['note', 5, 1.2, 'the tall window']", "['note', 5.2, 2.3, 'the tall window']"),
])
print('ok')
