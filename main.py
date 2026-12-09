import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    pos = 3

    # Group queries by source; remember original order.
    by_src = {}
    for i in range(q):
        s = nums[pos + 3 * m + 2 * i]
        t = nums[pos + 3 * m + 2 * i + 1]
        by_src.setdefault(s, []).append((t, i))

    ans = [-1] * q

    # Fast path: no edges at all — only s == t is reachable (distance 0).
    if m == 0:
        for s, qlist in by_src.items():
            for t, i in qlist:
                if t == s:
                    ans[i] = 0
        out = "\n".join(str(a) for a in ans) + "\n"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name.replace(".in", ".out")), "w") as f:
            f.write(out)
        return

    # Build adjacency as flat CSR arrays: off[u]..off[u+1] indexes to/v/w.
    degree = [0] * n
    eu = [0] * m
    ev = [0] * m
    ew = [0] * m
    for i in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        eu[i] = u
        ev[i] = v
        ew[i] = w
        degree[u] += 1
    off = [0] * (n + 1)
    for u in range(n):
        off[u + 1] = off[u] + degree[u]
    to = [0] * m
    wt = [0] * m
    cur = off[:-1][:]
    for i in range(m):
        j = cur[eu[i]]
        cur[eu[i]] = j + 1
        to[j] = ev[i]
        wt[j] = ew[i]

    dist = [0] * n
    stamp = [0] * n
    mark = 0

    for s, qlist in by_src.items():
        # Targets still needed for this source (unique, excluding s itself).
        need = {}
        for t, i in qlist:
            if t == s:
                ans[i] = 0
            else:
                need.setdefault(t, []).append(i)
        if not need:
            continue
        # Fast path: source with no outgoing edges reaches nothing.
        if off[s] == off[s + 1]:
            continue
        mark += 1
        dist[s] = 0
        stamp[s] = mark
        heap = [(0, s)]
        remaining = len(need)
        push = heappush
        pop = heappop
        off_l = off
        to_l = to
        wt_l = wt
        dist_l = dist
        stamp_l = stamp
        while heap and remaining:
            d, u = pop(heap)
            if stamp_l[u] != mark or d != dist_l[u]:
                continue
            lst = need.pop(u, None)
            if lst is not None:
                for i in lst:
                    ans[i] = d
                remaining -= 1
                if not remaining:
                    break
            for j in range(off_l[u], off_l[u + 1]):
                v = to_l[j]
                nd = d + wt_l[j]
                if stamp_l[v] != mark or nd < dist_l[v]:
                    dist_l[v] = nd
                    stamp_l[v] = mark
                    push(heap, (nd, v))

    out = "\n".join(str(a) for a in ans) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.replace(".in", ".out")), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
