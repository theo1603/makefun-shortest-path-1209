# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/theo1603/makefun-shortest-path-1209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/theo1603/makefun-shortest-path-1209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest-path answers for large sparse directed
graphs with non-negative integer weights (0 to 10^12), written for the
make.fun bounty above. Python 3.13, standard library only.

## How it runs

The entrypoint is `main.py` at the repository root. It reads the single
case in `/input/<id>.in` and writes one answer per query to
`/output/<id>.out`: the exact least total weight from `s` to `t`, or
`-1` when `t` is unreachable. (With no `/input` directory it falls back
to stdin/stdout, which only happens in local runs.)

Input format: first line `N M Q`, then `M` lines `u v w` (a directed
edge of weight `w`), then `Q` lines `s t`. Nodes are numbered
`0` to `N-1`.

## Method

- Queries are grouped by source and deduplicated by target, so repeated
  pairs cost one lookup, and one search runs per distinct source.
- Each search stops as soon as every target asked from that source is
  settled; unreachable targets are left at `-1`.
- The distance array and target marks are reused across sources and
  reset through a "touched" list, so many-source cases never pay for a
  fresh N-entry list per source.
- The search is Dijkstra over a binary heap, except when every edge
  weight is at most 64 and the graph is dense enough for distance
  levels to be crowded: then Dial's bucket algorithm (circular buckets
  of width `max_weight + 1`, plus a small heap of the distance levels
  currently present so sparse levels are never scanned one by one)
  settles nodes in the same order with cheaper queue operations.
- All arithmetic is exact Python integer arithmetic, so answers past
  2^53 stay exact. Zero-weight edges and cycles, parallel edges,
  self-loops, repeated queries and `s == t` (answer `0`) are handled.

## Local check

```sh
python3 main.py < case.in
```

with a case in the format above prints the answers, one per line.

## License

MIT, see `LICENSE`.

---

Built for [make.fun](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).
