[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cendelobening/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cendelobening/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Pure-stdlib Python 3.13 solver for directed weighted shortest paths. Reads one
case from `/input/<id>.in`, writes exact integer answers to `/output/<id>.out`.

## Strategy

- **Grouped Dijkstra**: queries are grouped by source; one `heapq` Dijkstra
  run per distinct source instead of one per query.
- **Early stop**: each run stops as soon as every target of that source is
  settled — no wasted work past the last needed node.
- **Stamp arrays**: distances are reset between sources with a timestamp
  (`stamp`) array instead of allocating a fresh list of N entries per source,
  which keeps the many-sources case fast.
- **Cached pairs**: repeated `(s, t)` queries within a source are answered
  from the single Dijkstra run (each distinct target settled once).
- **Flat CSR adjacency**: edges live in flat `off`/`to`/`wt` arrays for a
  tight inner relaxation loop.
- **Fast parsing**: the whole input is read as bytes and split once with
  `map(int, data.split())`.
- **Exact integers**: all weights and distances stay Python `int` — no floats,
  so answers past 2^53 stay exact. Zero-weight edges and cycles, self-loops,
  parallel edges, and `s == t` (answer 0) are all handled.
- **M = 0 fast path**: with no edges, only `s == t` is reachable.
