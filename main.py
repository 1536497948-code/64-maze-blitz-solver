import sys, os, glob
from collections import deque

def solve_one(data, pos):
    # data: bytes, pos: index into lines? Instead parse in solve_batch
    pass

def solve_batch(text):
    # text: bytes of whole input file
    lines = text.splitlines()
    if not lines:
        return []
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        # skip possible blank lines (grader says none, but be safe)
        while idx < len(lines) and lines[idx] == b'':
            idx += 1
        r, c = map(int, lines[idx].split()); idx += 1
        rows = lines[idx:idx+r]; idx += r
        W = c + 2
        # flat grid padded with '#'
        grid = bytearray(b'#' * ((r+2)*W))
        s = -1; e = -1
        for i, row in enumerate(rows):
            base = (i+1)*W + 1
            grid[base:base+c] = row
            # find S/E in this row (bytes find is C-speed)
            j = row.find(b'S')
            if j != -1:
                s = base + j
            j = row.find(b'E')
            if j != -1:
                e = base + j
        # BFS layer by layer, flat indices, dist as list of int
        dist = [-1] * ((r+2)*W)
        dq = deque()
        dq.append(s); dist[s] = 0
        # local bindings for speed
        g = grid; d = dist
        while dq:
            cur = dq.popleft()
            dc = d[cur]
            nd = dc + 1
            # 4 neighbours
            n = cur - W
            if g[n] != 35 and d[n] == -1:
                if n == e:
                    out.append(str(nd)); break
                d[n] = nd; dq.append(n)
            n = cur + W
            if g[n] != 35 and d[n] == -1:
                if n == e:
                    out.append(str(nd)); break
                d[n] = nd; dq.append(n)
            n = cur - 1
            if g[n] != 35 and d[n] == -1:
                if n == e:
                    out.append(str(nd)); break
                d[n] = nd; dq.append(n)
            n = cur + 1
            if g[n] != 35 and d[n] == -1:
                if n == e:
                    out.append(str(nd)); break
                d[n] = nd; dq.append(n)
        else:
            out.append('-1' if d[e] == -1 else str(d[e]))
            continue
        # if we broke out with answer, continue to next maze (already appended)
    return out

def main():
    in_files = sorted(glob.glob('/input/*.in'))
    if in_files:
        os.makedirs('/output', exist_ok=True)
        for f in in_files:
            stem = os.path.splitext(os.path.basename(f))[0]
            with open(f, 'rb') as fh:
                data = fh.read()
            ans = solve_batch(data)
            with open(f'/output/{stem}.out', 'w') as out:
                out.write('\n'.join(ans) + ('\n' if ans else ''))
    else:
        # local / sample mode: stdin -> stdout
        data = sys.stdin.buffer.read()
        if data:
            ans = solve_batch(data)
            sys.stdout.write('\n'.join(ans) + ('\n' if ans else ''))

if __name__ == '__main__':
    main()
