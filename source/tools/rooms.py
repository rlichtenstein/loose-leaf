"""Shared helpers for writing room maps into src/core.js.

room(...) validates sizes and returns the JS for one room; put_rooms() replaces (or inserts) a
ROOMSn block, always just before `const WORLDS = [` and never touching the other worlds."""
import re

def room(id, name, paper, cx, cy, cw, ch, rows):
    assert len(rows) == ch * 12, (id, 'rows', len(rows))
    bad = [(i, len(r), r) for i, r in enumerate(rows) if len(r) != cw * 20]
    assert not bad, (id, bad)
    body = ',\n'.join("    '%s'" % r for r in rows)
    return "  { id: '%s', name: \"%s\", paper: '%s', cx: %d, cy: %d, cw: %d, ch: %d, map: [\n%s,\n  ] }," % (id, name, paper, cx, cy, cw, ch, body)

def put_rooms(path, n, header, rooms):
    """Write `const ROOMS<n> = [...]` (with a header comment) into core.js."""
    block = "/* %s */\nconst ROOMS%d = [\n%s\n];\n" % (header, n, '\n'.join(rooms))
    s = open(path).read()
    pat = re.compile(r"/\* [^*]*?\*/\nconst ROOMS%d = \[\n.*?\n\];\n" % n, re.S)
    if pat.search(s):
        s = pat.sub(lambda m: block, s, count=1)
    else:
        s = s.replace('\nconst WORLDS = [', '\n' + block + '\nconst WORLDS = [', 1)
    open(path, 'w').write(s)

def patch(path, pairs):
    s = open(path).read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, s.count(a), a[:100])
        s = s.replace(a, b)
    open(path, 'w').write(s)
