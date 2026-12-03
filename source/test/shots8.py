"""Screenshots of World 8 rooms, swimming, the drawing and the tool card.  python3 test/shots8.py"""
import asyncio, json, pathlib, sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / 'shots'; OUT.mkdir(exist_ok=True)
W = int(sys.argv[1]) if len(sys.argv) > 1 else 7  # zero-based world index

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 960, 'height': 600})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        await pg.goto('file://' + str(ROOT / 'page.html'))
        await pg.wait_for_timeout(400)
        rooms = await pg.evaluate('''(W) => {
          const L = window.__LL;
          for (let i = 0; i < W; i++) L.game.worlds[i] = { v: 1, powers: {}, got: [], broken: [], book: -1, layer: 0, explored: [0], time: 0, deaths: 0, done: true };
          L.enterWorld(W, false);
          return L.world.rooms.map(r => r.id);
        }''', W)
        print('rooms', rooms)
        async def shot(name, js, frames=40):
            await pg.evaluate(js)
            await pg.evaluate(f'''() => {{ const L = window.__LL; for (let i = 0; i < {frames}; i++) L.tick(); L.updateCamera(true); L.render(); }}''')
            await pg.screenshot(path=str(OUT / f'w{W+1}_{name}.png'))
        for ri, rid in enumerate(rooms):
            # drop the doodle in the middle of each room, with every tool
            await shot(rid, f'''() => {{ const L = window.__LL, s = L.s, r = L.world.rooms[{ri}];
              s.enemies.length = 0; for (const k in s.powers) s.powers[k] = true; s.room = {ri}; s.p.inv = 0;
              const W2 = L.world.W, t = (x, y) => L.world.tiles[y * W2 + x];
              let px = r.x0 + 9, py = r.y0 + 1;
              search: for (let y = r.y0 + 1; y < r.y0 + r.th - 1; y++) for (const x of [r.x0 + 9, r.x0 + 5, r.x0 + 14, r.x0 + 2, r.x0 + 17]) if (!t(x, y) && !t(x, y + 1)) {{ px = x; py = y; break search; }}
              s.p.x = px * 16 + 2; s.p.y = py * 16; s.p.vx = 0; s.p.vy = 0;
              L.closeMenu && L.closeMenu(); }}''', 6)
        print('errors', errs[:10])
        await b.close()

asyncio.run(main())
