import os
from heapq import heappush, heappop


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(in_dir + '/' + name, 'rb') as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Build CSR adjacency: ptr offsets, to[], w[].
    deg = [0] * n
    ei = 3
    for k in range(m):
        deg[nums[ei + 3 * k]] += 1
    ptr = [0] * (n + 1)
    acc = 0
    for i in range(n):
        acc += deg[i]
        ptr[i + 1] = acc
    to = [0] * m
    w = [0] * m
    cur = ptr[:-1][:]
    for k in range(m):
        u = nums[ei + 3 * k]
        p = cur[u]
        cur[u] = p + 1
        to[p] = nums[ei + 3 * k + 1]
        w[p] = nums[ei + 3 * k + 2]

    # Group queries by source, dedupe repeated (s, t) pairs.
    qi = 3 + 3 * m
    ans = [0] * q
    by_src = {}
    for i in range(q):
        s0 = nums[qi + 2 * i]
        t0 = nums[qi + 2 * i + 1]
        d = by_src.get(s0)
        if d is None:
            by_src[s0] = {t0: [i]}
        else:
            lst = d.get(t0)
            if lst is None:
                d[t0] = [i]
            else:
                lst.append(i)

    dist = [0] * n
    seen = [0] * n
    mark = 0
    push = heappush
    pop = heappop
    ptr_l = ptr
    to_l = to
    w_l = w
    dist_l = dist
    seen_l = seen
    for src, tmap in by_src.items():
        mark += 1
        dist_l[src] = 0
        seen_l[src] = mark
        heap = [(0, src)]
        remaining = len(tmap)
        while heap and remaining:
            du, u = pop(heap)
            if du != dist_l[u] or seen_l[u] != mark:
                continue
            lst = tmap.get(u)
            if lst is not None:
                for i in lst:
                    ans[i] = du
                remaining -= 1
                if remaining == 0:
                    break
            pu = ptr_l[u]
            pv = ptr_l[u + 1]
            for e in range(pu, pv):
                v = to_l[e]
                nd = du + w_l[e]
                if seen_l[v] != mark or nd < dist_l[v]:
                    dist_l[v] = nd
                    seen_l[v] = mark
                    push(heap, (nd, v))
        if remaining:
            # Heap exhausted: every reachable node is settled.
            for t0, lst in tmap.items():
                val = dist_l[t0] if seen_l[t0] == mark else -1
                for i in lst:
                    ans[i] = val

    out = '\n'.join(map(str, ans)) + '\n'
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + '/' + name[:-3] + '.out', 'w') as f:
        f.write(out)


main()
