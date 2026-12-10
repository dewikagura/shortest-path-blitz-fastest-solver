# Shortest Path Blitz — one Dijkstra search per distinct source.
# File in / file out: reads /input/<id>.in, writes /output/<id>.out.
# Stdlib only. Exact integer arithmetic throughout; no floats anywhere.
import os
from heapq import heappush, heappop


def main():
    names = os.listdir('/input')
    in_name = names[0]
    with open(os.path.join('/input', in_name), 'rb') as f:
        raw = f.read()
    nums = list(map(int, raw.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    qbase = 3 + 3 * m
    ans = [''] * q

    if m == 0:
        # No edges: 0 iff s == t, else -1. No heap is ever built.
        for qi in range(q):
            s = nums[qbase + 2 * qi]
            t = nums[qbase + 2 * qi + 1]
            ans[qi] = '0' if s == t else '-1'
        _write(in_name, ans)
        return

    # ---- adjacency: one list of (target, weight) pairs per node ----
    adj = [[] for _ in range(n)]
    for i in range(m):
        adj[nums[3 + 3 * i]].append((nums[3 + 3 * i + 1], nums[3 + 3 * i + 2]))

    # ---- group queries by source (repeated pairs collapse to one search) ----
    by_src = {}
    for qi in range(q):
        s = nums[qbase + 2 * qi]
        t = nums[qbase + 2 * qi + 1]
        grp = by_src.get(s)
        if grp is None:
            by_src[s] = [(qi, t)]
        else:
            grp.append((qi, t))

    dist = [0] * n
    seen = [0] * n
    tseen = [0] * n
    mark = 0
    push = heappush
    pop = heappop

    for s, qlist in by_src.items():
        mark += 1
        need = 0
        for qi, t in qlist:
            if t == s:
                ans[qi] = '0'
            elif tseen[t] != mark:
                # First sight of this distinct target for this source.
                tseen[t] = mark
                need += 1
        if need == 0:
            continue
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        got = 0
        while heap:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            if tseen[u] == mark:
                got += 1
                if got == need:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = mark
                    push(heap, (nd, v))
        for qi, t in qlist:
            if ans[qi] == '':
                ans[qi] = str(dist[t]) if seen[t] == mark else '-1'

    _write(in_name, ans)


def _write(in_name, ans):
    if in_name.endswith('.in'):
        out_name = in_name[:-3] + '.out'
    else:
        out_name = in_name + '.out'
    os.makedirs('/output', exist_ok=True)
    with open(os.path.join('/output', out_name), 'w') as f:
        f.write('\n'.join(ans))
        f.write('\n')


if __name__ == '__main__':
    main()
