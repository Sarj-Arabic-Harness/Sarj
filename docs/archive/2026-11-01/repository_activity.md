# Sarj repository activity audit

> Historical snapshot; use [the current 500-case guide](../../BENCHMARK.md) for operations. Original populations and findings below remain historical.

## Additional read-only check on 22 October 2026

The remote `full-agentic-loop-structure` branch now points to `b85315bc57a95a4ced88361a273cccbf50b512c8`, “Implement ten reviewed scenarios and lightweight Arabic user simulation”. Its runtime, scenario packages and schema interfaces were read through `FETCH_HEAD`. The local branch remains at `5d4dec0` with uncommitted education/healthcare work; this newer commit was not merged. The expanded [48-case development corpus](../../../benchmark/README.md) shares its task envelope but uses a separate local runner. The [interface comparison](../../../benchmark/UPSTREAM_COMPATIBILITY.md) records concrete integration gaps. The dated history below remains an earlier snapshot.

## Earlier snapshot

GitHub API activity was inspected read-only on 20 October 2026; remote branch refs were fetched again on 21 October. Times use Asia/Beirut (UTC+03:00). The new team evaluation commit was fast-forwarded into local `sarj-development`, preserving the planning work. No remote state was changed. PR/issue/CI observations below retain their 20 October date.

## Remote branches and verified authors

| Branch | Current commit | Commit author name / GitHub login | Authored in Beirut time | Observed work |
| --- | --- | --- | --- | --- |
| `full-agentic-loop-structure` | [`5d4dec0`](https://github.com/Sarj-Arabic-Harness/Sarj/commit/5d4dec0eddb95a576a165dd7ef5812b2421075b1) | Mohamad-HK22 / `Mohamad-HK22` | 21 October 2026, 09:51:59 | Five separate evaluation axes, shared communication rubric and `0.5-draft` template/commercial example; extends the previous full-loop scaffold. |
| `main` | [`a3cd1ea`](https://github.com/Sarj-Arabic-Harness/Sarj/commit/a3cd1eab9ca8e58b0bdb36a2d640188eab0ba6b4) | Mohamad-HK22 / `Mohamad-HK22` | 13 October 2026, 07:49 | Removes the 25 starter-kit files, totaling 7,376 text lines, and adds `.DS_Store`; current tree contains only `.DS_Store`. The audit does not establish why. |
| `sythetic_10` | [`812d488`](https://github.com/Sarj-Arabic-Harness/Sarj/commit/812d48847496d6261874a43d7875a344e675a9fd) | MayssaHH / `MayssaHH` | 12 October 2026, 11:38 | Runnable ten-scenario teaching kit, deterministic stateful Python environment, predicate grader, sample traces and tests. The commit also carries a Copilot co-author footer. |

These identities are commit metadata, not inferred assignments or evidence of anyone's current unpushed work.

## Branch relationship and local work

The remote history is `812d488` -> `a3cd1ea` -> `2fd6071` -> `5d4dec0`. The full-loop branch is two commits ahead of `main`, with no commits behind it. Thus the starter commit is already an ancestor of `main`; its implementation files were subsequently removed there. It is inaccurate to describe the starter as merely unmerged.

The local `sarj-development` HEAD is now `5d4dec0eddb95a576a165dd7ef5812b2421075b1`. Local uncommitted pilot work adds four runnable cases, domain handlers, a shared runner, graders, tests and translation preparation on that team base. It remains local and is not attributed to remote collaborators. The existing five domain example files are retained; the pilot has its own `pilot/` task records.

## Collaboration and CI surfaces

- Pull requests across all states: none returned.
- Open issues: none returned.
- GitHub Actions workflows: zero.
- Recent Actions runs: none returned.
- Check runs and commit statuses for `2fd6071`: zero. GitHub's combined-status endpoint returns `pending` with an empty statuses list; this is absence of checks, not evidence of a failed or running build.

## Relevance to the four task specifications

No committed `ES2`, `ET1`, `HP1`, or `HC1` identifiers were found in the fetched full-loop tree; the new local implementation supplies them. The existing education example is `education-001-ar`, a read-only weighted-grade inquiry; the healthcare example is `healthcare-001-ar`, an appointment booking with scoped confirmation and read-back. The remote tree still describes five domains. It has no implemented runner/model adapter and no executable domain handlers or checkers; `scripts/validate.py` performs construction checks only.

The separate starter remains useful for execution mechanics and tests, but its task/schema contract differs from `0.4-draft`; it is not integrated into the full-loop scaffold. The fetched team update supplies the evaluation contract, not implementations of the four selected cases. Current remote evidence does not show a collaborator already implementing them. This does not establish the absence of unpushed work.

## Evidence calls

Read-only endpoints inspected: repository metadata; paginated branch list; recent commits on all three branches; commit detail for `a3cd1ea`; recursive tree for `2fd6071`; `main...full-agentic-loop-structure` comparison; all-state PR listing; open issues; Actions workflows/runs; check runs; combined commit status. Committed task files and local HEAD were inspected with `git show`, `git grep` and `git rev-parse`.
