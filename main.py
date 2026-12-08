#!/usr/bin/env python3
"""0/1 Knapsack Blitz — MakeFun entry.

Exact 0/1 knapsack over a batch of cases. Reads the only file in
/input (<id>.in) and writes the maximum total value per case to
/output/<id>.out, one line per case, in input order.

Every case is guaranteed to meet at least one of four bounds, and the
solver picks, case by case, the method that is fast under a bound the
case meets:

  * total weight of usable items <= W   -> take everything (sum)
  * n * W <= 2.5e6                      -> DP over capacities
  * n * total value <= 2.5e6            -> DP over values
  * n <= 34                             -> meet in the middle
  * otherwise                           -> Pareto frontier of
                                           non-dominated (weight,
                                           value) pairs

Standard library only; deterministic; no clock, no randomness.
"""

import os
from bisect import bisect_right

DP_LIMIT = 2_500_000
MITM_MAX_N = 34


def dp_capacity(ws, vs, W):
    """dp[w] = best value with total weight exactly <= w (descending fill)."""
    dp = [0] * (W + 1)
    hi = 0
    for wi, vi in zip(ws, vs):
        hi += wi
        if hi > W:
            hi = W
        d = dp
        for w in range(hi, wi - 1, -1):
            nv = d[w - wi] + vi
            if nv > d[w]:
                d[w] = nv
    # dp[w] is the best value among subsets weighing exactly w (0 when
    # none); the best feasible subset may weigh less than W, so the
    # answer is the max over the whole table.
    return max(dp)


def dp_value(ws, vs, W, tot_v):
    """dp[v] = least weight achieving value v; answer is max v with dp[v] <= W."""
    inf = float("inf")
    dp = [inf] * (tot_v + 1)
    dp[0] = 0
    cur = 0
    for wi, vi in zip(ws, vs):
        d = dp
        for v in range(cur, -1, -1):
            nw = d[v] + wi
            if nw < d[v + vi]:
                d[v + vi] = nw
        cur += vi
    for v in range(tot_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _subsets(ws, vs):
    pairs = [(0, 0)]
    for wi, vi in zip(ws, vs):
        pairs += [(w + wi, v + vi) for (w, v) in pairs]
    return pairs


def meet_in_middle(ws, vs, W):
    h = len(ws) // 2
    a = _subsets(ws[:h], vs[:h])
    b = _subsets(ws[h:], vs[h:])
    # Prune B to non-dominated pairs: sorted by weight, values strictly rising.
    b.sort()
    bw = []
    bv = []
    best = -1
    for w, v in b:
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    for w, v in a:
        if w > W:
            continue
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            nv = v + bv[i]
            if nv > ans:
                ans = nv
    return ans


def pareto(ws, vs, W):
    """Frontier of non-dominated (weight, value) pairs, merged item by item."""
    frontier = [(0, 0)]
    for wi, vi in zip(ws, vs):
        grown = [(w + wi, v + vi) for (w, v) in frontier if w + wi <= W]
        merged = sorted(frontier + grown)
        new = []
        best = -1
        for w, v in merged:
            if v > best:
                best = v
                new.append((w, v))
        frontier = new
    return frontier[-1][1]


def solve_case(ws_all, vs_all, W):
    # Keep only usable items: weight at most W (heavier can never be
    # taken) and value above 0 (a zero-value item never raises the max).
    ws = []
    vs = []
    tot_w = 0
    tot_v = 0
    for wi, vi in zip(ws_all, vs_all):
        if wi <= W and vi > 0:
            ws.append(wi)
            vs.append(vi)
            tot_w += wi
            tot_v += vi
    n = len(ws)
    if n == 0:
        return 0
    if tot_w <= W:
        return tot_v
    if n * W <= DP_LIMIT:
        return dp_capacity(ws, vs, W)
    if n * tot_v <= DP_LIMIT:
        return dp_value(ws, vs, W, tot_v)
    if n <= MITM_MAX_N:
        return meet_in_middle(ws, vs, W)
    return pareto(ws, vs, W)


def main() -> int:
    in_dir = "/input"
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        ws_all = [0] * n
        vs_all = [0] * n
        for i in range(n):
            ws_all[i] = nums[pos]
            vs_all[i] = nums[pos + 1]
            pos += 2
        out.append(str(solve_case(ws_all, vs_all, W)))

    stem = os.path.splitext(names[0])[0]
    out_path = os.path.join("/output", stem + ".out")
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
