"""Shortest Path Blitz solver.

Reads the single case in /input/<id>.in and writes answers to
/output/<id>.out (falls back to stdin/stdout when /input is absent,
which only happens in local runs).

Method
------
Queries are grouped by source (deduplicated by target), and one
search runs per distinct source, stopping as soon as every target
asked from that source is settled.  The distance array and the
target marks are reused across sources and reset through a
"touched" list, so many-source cases never pay for a fresh
N-entry list per source.

The search is Dijkstra over a binary heap, except when every edge
weight is at most 64 and the graph is dense enough for distance
levels to be crowded: then Dial's bucket algorithm (circular
buckets of width max_weight + 1, with a small heap of the distance
levels currently present so sparse levels are never scanned one by
one) settles nodes in the same order with cheaper queue operations.

All arithmetic is exact Python integer arithmetic, so answers past
2**53 stay exact.  Zero-weight edges and cycles, parallel edges,
self-loops, repeated queries, s == t (answer 0) and unreachable
targets (answer -1) are all handled.
"""

import heapq
import os
import sys

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    end = 3 + 3 * m

    if m == 0:
        it = iter(nums[3:3 + 2 * q])
        return ("\n".join("0" if s == t else "-1"
                           for s, t in zip(it, it)) + "\n").encode()

    max_w = max(nums[5:end:3])
    adj = [[] for _ in range(n)]
    it = iter(nums[3:end])
    for u, v, w in zip(it, it, it):
        adj[u].append((v, w))

    # Group query indices by source: source -> {target: [indices]}
    by_source = {}
    it = iter(nums[end:end + 2 * q])
    for idx, (s, t) in enumerate(zip(it, it)):
        targets = by_source.get(s)
        if targets is None:
            by_source[s] = {t: [idx]}
        else:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [idx]
            else:
                lst.append(idx)

    answers = [-1] * q
    dist = [INF] * n
    is_target = bytearray(n)
    heappop = heapq.heappop
    heappush = heapq.heappush
    use_dial = max_w <= 64 and 2 * m > 3 * n

    for s, targets in by_source.items():
        for t in targets:
            is_target[t] = 1
        remaining = len(targets)
        touched = [s]
        dist[s] = 0

        if use_dial:
            width = max_w + 1
            buckets = [[] for _ in range(width)]
            bucket_dist = [-1] * width
            buckets[0].append(s)
            bucket_dist[0] = 0
            levels = [0]
            while levels and remaining:
                cur = heappop(levels)
                slot = cur % width
                if bucket_dist[slot] != cur:
                    continue
                bucket = buckets[slot]
                while bucket:
                    u = bucket.pop()
                    if dist[u] != cur:
                        continue
                    if is_target[u]:
                        for idx in targets[u]:
                            answers[idx] = cur
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = cur + w
                        if nd < dist[v]:
                            if dist[v] == INF:
                                touched.append(v)
                            dist[v] = nd
                            slot_v = nd % width
                            bucket_v = buckets[slot_v]
                            if not bucket_v:
                                bucket_dist[slot_v] = nd
                                heappush(levels, nd)
                            bucket_v.append(v)
        else:
            heap = [(0, s)]
            while heap:
                d, u = heappop(heap)
                if d != dist[u]:
                    continue
                if is_target[u]:
                    for idx in targets[u]:
                        answers[idx] = d
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(heap, (nd, v))

        for v in touched:
            dist[v] = INF
        for t in targets:
            is_target[t] = 0

    return ("\n".join(map(str, answers)) + "\n").encode()


def main():
    try:
        names = [name for name in os.listdir("/input") if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as fh:
            fh.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
