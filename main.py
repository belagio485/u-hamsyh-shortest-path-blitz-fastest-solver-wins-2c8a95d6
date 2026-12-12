import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))
    by_src = {}
    ans = [-1] * q
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = [(t, i)]
        else:
            d.append((t, i))
    dist = [INF] * n
    tgt = [None] * n
    for s, qlist in by_src.items():
        distinct = []
        for t, i in qlist:
            lst = tgt[t]
            if lst is None:
                tgt[t] = [i]
                distinct.append(t)
            else:
                lst.append(i)
        touched = [s]
        dist[s] = 0
        heap = [(0, s)]
        rem = len(distinct)
        push = heappush
        pop = heappop
        while heap and rem:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            lst = tgt[u]
            if lst is not None:
                for i in lst:
                    ans[i] = du
                rem -= 1
                if rem == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for u in touched:
            dist[u] = INF
        for t in distinct:
            tgt[t] = None
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


main()
