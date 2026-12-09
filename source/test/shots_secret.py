"""Screenshots of the secret scraps: each world's hiding place, the pickup toast, the map star,
the true ending and the title.  python3 test/shots_secret.py [world numbers...]"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / 'shots'; OUT.mkdir(exist_ok=True)
ONLY = [int(a) for a in sys.argv[1:]]

SETUP = '''(found) => {
  const L = window.__LL;
  for (let i = 0; i < 12; i++) L.game.worlds[i] = { v: 1, powers: {}, got: found.includes(i) ? ['z'] : [], broken: [], book: -1, layer: 0, explored: [0], time: 0, deaths: 0, done: true };
  for (const k of ['erase','pencil','dash','flip','tape','plane','brush','magnet','card','spring','umbrella','snorkel','flashlight','mittens','balloon','boots']) L.game.powers[k] = true;
}'''

PLACE = '''(w) => {
  const L = window.__LL; L.enterWorld(w, false);
  const s = L.s, W = L.world, z = W.ents.find(e => e.k === 'secret');
  s.enemies.length = 0; s.p.inv = 0;
  const r = W.rooms[z.room], t = (x, y) => W.tiles[y * W.W + x];
  const zx = Math.floor(z.x / 16), zy = Math.floor(z.y / 16);
  let best = null, bd = 1e9;
  for (let y = r.y0 + 1; y < r.y0 + r.th - 1; y++) for (let x = r.x0 + 1; x < r.x0 + r.tw - 1; x++) {
    if (t(x, y) || t(x, y - 1) || !t(x, y + 1)) continue;
    const d = Math.hypot(x - zx, y - zy); if (d < 3.5) continue;
    if (d < bd) { bd = d; best = [x, y]; }
  }
  s.room = z.room; s.p.x = best[0] * 16 + 2; s.p.y = best[1] * 16 + 2; s.p.vx = s.p.vy = 0;
  for (let i = 0; i < 3; i++) L.tick(); L.updateCamera(true); L.render(); L.renderHud();
  return [r.id, zx, zy, best];
}'''


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 960, 'height': 600})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        await pg.goto('file://' + str(ROOT / 'page.html'))
        await pg.wait_for_timeout(400)
        await pg.evaluate(SETUP, [0, 3, 6])
        for w in range(12):
            if ONLY and w + 1 not in ONLY: continue
            info = await pg.evaluate(PLACE, w)
            print('world', w + 1, info)
            await pg.screenshot(path=str(OUT / f'secret_w{w+1}.png'))
        if not ONLY:
            # pick one up: the toast with the very last drawing
            await pg.evaluate(PLACE, 1)
            await pg.evaluate('''() => { const L = window.__LL, s = L.s, z = L.world.ents.find(e => e.k === 'secret');
              s.p.x = z.x; s.p.y = z.y; for (let i = 0; i < 4; i++) L.tick(); L.render(); L.renderHud(); }''')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / 'secret_toast.png'))
            await pg.evaluate('() => window.__LL.openMenu()')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / 'secret_map.png'))
            await pg.evaluate('() => window.__LL.closeMenu()')
            await pg.evaluate(SETUP, list(range(12)))
            await pg.evaluate('() => window.__LL.openTrueEnd()')
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=str(OUT / 'secret_trueend.png'))
            await pg.evaluate('() => { document.getElementById("sheetEnd").hidden = true; window.__LL.openTitle(); }')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / 'secret_title.png'))
        print('errors', errs[:10])
        await b.close()

asyncio.run(main())
