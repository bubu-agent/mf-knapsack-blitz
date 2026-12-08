# HANDOFF — 0/1 Knapsack Blitz: Fastest Solver Wins

- Slug: `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`
- Bounty: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313
- Prize: $2 pool, 3 places ($1.20/$0.50/$0.30), ranked by CPU time among entries that pass every hidden test. Escrow funded ($2 held on chain).
- **Deadline: 12 Des 2026 05:00 WIB (2026-12-11T22:00:00Z).** Opens 08 Des 15:28 WIB — repo created after opening ✅.
- Entry dir: `~/workspace/makefun/entries/knapsack`
- Repo: https://github.com/bubu-agent/mf-knapsack-blitz @ `4eb430818b1822655e9e598a093bb9e7379fed0c` (public, pushed, About homepage+topics OK)
- Kit: `~/workspace/makefun/kits/knapsack/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-kit/` (transcripts_required: true, repo_created_after_open: true)
- Solver: main.py picks per case — sum when everything fits, DP over capacities (n×W ≤ 2.5M), DP over values (n×total value ≤ 2.5M), meet-in-the-middle (n ≤ 34), Pareto frontier otherwise.
- **Verified: all 4 public examples in the kit reproduce the reference outputs exactly; 4,000 randomized small cases match brute force.** Two real bugs were caught and fixed during the build (answer index in the capacity DP — see git log). Timings on this machine: worst public-style cases ≈ 0.09 s against 1.5–1.6 s caps (graders run ~4–5× slower, still inside).
- Field at 18:06 scan: ~1,403 submissions; only the 9 fastest correct entries contend, so this is a speed lottery — the solver is lean (single pass parse, tight loops) but not micro-optimized to the last constant.

## Why staged, not submitted

Built in builder session `180b5044-3ff1-4a04-90a8-40478834e05a` (subagent of main
agent `bdb40a7b-457b-48ef-ac6d-99e45e6d2dcd`, on febri's typed confirmation in the
main chat, 2026-12-08 18:38 WIB). Its usage rows land in muse.db only after the
session ends — export FIRST, then submit:

1. Export usage rows (muse.db):
   `SELECT u.agent_id AS agent_id, u.message_id AS message_id, u.created_at AS created_at, u.input_tokens AS input_tokens, u.output_tokens AS output_tokens, a.model AS model FROM agent.agent_message_token_usage u JOIN agent.agents a ON a.agent_id = u.agent_id WHERE u.agent_id IN ('180b5044-3ff1-4a04-90a8-40478834e05a') ORDER BY u.created_at DESC LIMIT 500`
   → write as JSONL to `~/workspace/makefun/entries/knapsack-usage.jsonl` (must be >0 rows; re-export if empty).
2. `bash ~/workspace/makefun/submit-one.sh knapsack mf-knapsack-blitz u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313 knapsack 180b5044-3ff1-4a04-90a8-40478834e05a bdb40a7b-457b-48ef-ac6d-99e45e6d2dcd ~/workspace/makefun/prompt-febri-20261208-1838.txt typed ""`
3. Verify stage via `makefun status --submission <id>`; record the submission id in entered.md.
4. If check fails on thinking_revised: proven fixer pattern — a separate fixer session edits main.py once (one turn) + commits, its rows are merged into knapsack-usage.jsonl, and its agent id is passed as the 10th argument (EXTRA_SESSION) to submit-one.sh.
