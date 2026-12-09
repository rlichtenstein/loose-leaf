"""Edit individual rows of one room in src/core.js.

setrows(n, room_id, {row: (old, new)}) finds `const ROOMS<n>` (n=1 means the plain ROOMS array),
then the room with that id, and swaps the given map rows. Each old row must match exactly, so a
re-run (or a stale guess) fails loudly instead of corrupting the map."""
import re

CORE = 'src/core.js'

def setrows(n, room_id, edits, path=CORE):
    s = open(path).read()
    name = 'ROOMS' if n == 1 else 'ROOMS%d' % n
    start = s.index('\nconst %s = [\n' % name)
    end = s.index('\n];\n', start)
    block = s[start:end]
    rs = block.index("{ id: '%s'" % room_id)
    re_ = block.index('] },', rs)
    room = block[rs:re_]
    lines = room.split('\n')
    rows = [i for i, l in enumerate(lines) if re.match(r"^    '.*',$", l)]
    for r, (old, new) in edits.items():
        li = rows[r]
        cur = lines[li].strip()[1:-2]
        assert cur == old, (room_id, r, 'have', cur, 'expected', old)
        assert len(new) == len(old), (room_id, r, len(new), len(old))
        lines[li] = "    '%s'," % new
    room = '\n'.join(lines)
    block = block[:rs] + room + block[re_:]
    s = s[:start] + block + s[end:]
    open(path, 'w').write(s)
