# Current benchmark

[benchmark.current.json](../benchmark.current.json) selects **100 Arabic agent cases per domain**: 100 education and 100 healthcare, **200 total**. Family counts are ES2 50, ET6 50, HC1 34, HC2 33 and HC3 33.

[Start with the domain selection guide](DOMAIN_BENCHMARK.md). [Education workflow details](EDUCATION_WORKFLOWS.md) distinguish source content from Sarj environments and grading. The full original 500-workflow pool and 200 education conversation versions remain intact; exactly 100 education workflow identities are selected now. The extra 30 S2 LMS cases remain supplementary.

All English material, Arabic translations, previous results and Karnib's work remain intact. Human translation, task validity, simulator and semantic approvals remain pending. Engineering controls establish software behavior, not model success or pedagogical validity.

```sh
uv run python scripts/sarj.py tasks
uv run python scripts/sarj.py run --control positive --output runs/my-domain200-positive
uv run python scripts/sarj.py run --control negative --output runs/my-domain200-negative
uv run python scripts/run_hosted_benchmark.py --smoke --max-usd 1 --output runs/my-domain200-smoke
```

Keep credentials outside files and follow [data preparation](guides/cloning.md). Historical configurations stay explicit and never silently change the default.
