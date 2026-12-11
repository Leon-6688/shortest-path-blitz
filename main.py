import os
from heapq import heappush, heappop


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    in_name = names[0]
    for nm in names:
        if nm.endswith(".in"):
            in_name = nm
            break
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[i] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(t, i)]
            else:
                lst.append((t, i))

    dist = [0] * n
    seen = [0] * n
    tgt_seen = [0] * n
    token = 0

    for s, qlist in by_src.items():
        token += 1
        targets = {}
        for t, i in qlist:
            tgt_seen[t] = token
            lst = targets.get(t)
            if lst is None:
                targets[t] = [i]
            else:
                lst.append(i)
        remaining = len(targets)

        dist[s] = 0
        seen[s] = token
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap and remaining:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if tgt_seen[u] == token:
                for i in targets[u]:
                    ans[i] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != token or nd < dist[v]:
                    seen[v] = token
                    dist[v] = nd
                    push(heap, (nd, v))

    out_name = os.path.splitext(in_name)[0] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
