# Shortest Path Blitz — Fastest Solver Wins

[![Competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dewikagura/shortest-path-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/dewikagura/shortest-path-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on make.fun: the fastest exact shortest-path solver in Python 3.13,
standard library only.

## How it works

One Dijkstra search per distinct query source, with the work spent where it
matters:

- **Queries grouped by source.** All queries sharing a source are answered
  by a single search; repeated `(source, target)` pairs collapse to one
  answer, so 50,000 queries over 25 pairs cost 25 answers.
- **Early stop.** Each search stops the moment every distinct target of its
  source is settled — it never explores past the last answer asked.
- **Stamp-versioned arrays.** Distance, visited, and target marks live in
  flat arrays stamped per source, so a new source costs O(1) setup instead
  of an O(N) reset. This is what keeps the 458-source and 291-source tests
  cheap.
- **Exact integers, no floats.** Weights run to 10^12 and path totals past
  2^53, so every addition is exact Python integer arithmetic.
- **Edge cases handled:** self-loops, parallel edges (lightest wins),
  weight-0 edges and 0-cycles, `s == t` answering 0, unreachable answering
  `-1`, and the no-edges test answered without ever building a heap.

## Contract

- `main.py` at the repo root, Python 3.13, standard library only.
- **File in / file out:** reads `/input/<id>.in`, writes `/output/<id>.out`
  (stdin is closed and stdout is ignored by the grader).
- Input: `N M Q`, then `M` lines `u v w` (directed edge), then `Q` lines
  `s t`. Output: `Q` lines, the least total weight per query, or `-1`.

## Verification

- All 4 public examples pass byte-exact, including the practice test
  (13,003 nodes, 27,207 edges, 10,000 queries from 3 sources).
- 652 differential cases against an independent reference Dijkstra
  (separately structured: adjacency lists, dict distances, full search) —
  0 mismatches — covering edge graphs, no edges, random sparse graphs,
  chains, fan-outs, repeated pairs, many-ties (weights 0/1/2), road grids,
  many-source inputs, mixed graphs, and answers past 2^53, plus 12
  hand-built trap cases (self-loop `s == t`, parallel edges, 0-cycles,
  greedy-trap graphs, directed-only edges, unreachable targets).
- Two runs on the practice test produce byte-identical output.
- Practice test runs in ~0.13 s locally (Python start included), well under
  the 1.65 s cap with the required 2× margin.

## License

MIT — see [LICENSE](LICENSE).
