# Suite configurations

| Config | Population / purpose |
| --- | --- |
| `benchmark.en.model.json`, `benchmark.ar.model.json` | Five independent active families, 150 versions per language |
| `benchmark.en.controls.json`, `benchmark.ar.controls.json` | Engineering controls over those versions |
| `regression.model.json` | 48 legacy cases, two dialogue fixtures and ten native team workflows |
| `learner.en.interpreter.json`, `learner.ar.interpreter.json` | Authored tutor with a separately configured actual interpreter |

Single-family/language and evaluated-tutor fixture configurations are in
`../tasks/`. The complete selection is `verification/pre_review.suite.json` at the
repository root. Older top-level configs remain compatible; aliases are not
additional samples.
