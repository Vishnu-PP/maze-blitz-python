import os

# '#' -> 1 (blocked), every other byte -> 0 (open)
BLOCK = bytes(1 if c == 35 else 0 for c in range(256))


def solve(rows, R, C):
    W = C + 1  # one wall column per row also pads the left edge of the next row
    pad = b'#' * W
    g = pad + b'#'.join(rows) + b'#' + pad
    s = g.find(b'S')
    e = g.find(b'E')
    mark = bytearray(g.translate(BLOCK))  # 1 = wall; 2 = seen from S; 3 = seen from E
    mark[s] = 2
    mark[e] = 3
    fa = [s]
    fb = [e]
    da = db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            me, other, front = 2, 3, fa
        else:
            me, other, front = 3, 2, fb
        nxt = []
        push = nxt.append
        for p in front:
            q = p - W
            m = mark[q]
            if not m:
                mark[q] = me
                push(q)
            elif m == other:
                return da + db + 1
            q = p - 1
            m = mark[q]
            if not m:
                mark[q] = me
                push(q)
            elif m == other:
                return da + db + 1
            q = p + 1
            m = mark[q]
            if not m:
                mark[q] = me
                push(q)
            elif m == other:
                return da + db + 1
            q = p + W
            m = mark[q]
            if not m:
                mark[q] = me
                push(q)
            elif m == other:
                return da + db + 1
        if me == 2:
            fa = nxt
            da += 1
        else:
            fb = nxt
            db += 1
    return -1


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        lines = f.read().split(b'\n')
    t = int(lines[0])
    i = 1
    out = []
    for _ in range(t):
        r, c = lines[i].split()
        r = int(r)
        i += 1
        out.append(str(solve(lines[i:i + r], r, int(c))))
        i += r
    with open('/output/' + name[:-2] + 'out', 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
