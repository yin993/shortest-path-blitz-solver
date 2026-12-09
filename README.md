# Shortest Path Blitz Solver

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) on make.fun.

A Python 3.13 program (`main.py`, standard library only) that answers
single-source shortest path queries on large sparse directed graphs with
non-negative integer edge weights.

## I/O

Reads the single case file from `/input/<id>.in` and writes answers to
`/output/<id>.out`. Input: `N M Q`, then `M` lines `u v w` (directed edge),
then `Q` lines `s t`. Output: one exact integer per query in input order,
or `-1` when `t` is unreachable from `s`; `s == t` answers `0`.

## Design

- Fast integer parsing (`bytes.split` + `map(int, ...)`).
- CSR adjacency (flat `to`/`w` arrays + `ptr` offsets) built in one pass.
- Queries grouped by source; one `heapq` Dijkstra per distinct source,
  with a stamp array (no O(N) reset between sources) and early stop once
  that source's targets are all settled.
- Repeated `(s, t)` pairs deduplicated; exact Python integers throughout
  (answers can exceed 2^53), so parallel edges, 0-weight edges and zero
  cycles, self-loops, and unreachable targets are all handled exactly.

## Tests

- All 4 public examples byte-identical to `examples/reference/*.out`.
- 300 random small graphs verified against an independent Dijkstra
  implementation (including 0-weight edges, parallel edges, self-loops,
  duplicate queries, `s == t`).
- Practice test (`p1-practice.in`, 13,003 nodes / 27,207 edges /
  10,000 queries) in ~0.13 s locally, well under the 1.6 s cap.
