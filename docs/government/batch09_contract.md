# Tasks87–90 public output-format clarification

The original public requests named `nodes`, `id`, `actor`, `action`, `requires` and `status=planned` but did not explicitly declare `nodes` and `requires` as arrays, or define dependency references. The private graph check required these types. A Task89 response supplied strings in `requires`; treating that representation alone as model failure was not justified by the underspecified public contract.

The current requests explicitly describe the generic JSON types, unique IDs, dependency references and acyclicity for Tasks87/89. Task88 states the integer year and ISO date types. Task90 states numeric identifier/year types and a single record-level unknown value; its earlier per-case null map and string gazette number were reasonable representations under the underspecified original request, not evidence of a false equivalence claim. Task89 additionally specifies `currency=MAD`, making the private literal expectation publicly reachable. Models still choose the actual administrative steps, actors, IDs and dependencies from the full sources. No official rule, case input, event, private reference, grader or runtime is changed. See [exact before/after requests](batch09_contract_changes.json).

The [original campaign](batch09_live_pilot.md), including its predeclared bounded repeats, is preserved. Its graph-format findings are diagnostic construction evidence, not sufficient evidence of an administrative reasoning failure. A new frozen paired pilot tests the clarified contracts. Human source/Arabic/semantic/admission reviews remain pending.

## Retained follow-up evidence

The [clarified-contract and recovery report](batch09_contract_live_pilot.md) retains 9 fresh conditions under commit `5a883e4d7c03856ade155d845c42fe2969f0021d`. Original source material, case facts and private grading criteria remain unchanged. The [original report](batch09_live_pilot.md) preserves all39 original/repeat attempts. Current selected results contain 20/20 final answers and 3/20 conditions without automatic findings. These counts do not establish semantic success; all human reviews remain pending.
