# Source imports and method evidence

This directory separates an actual licensed content import from method inspiration.
Only MathDial has imported task content: eight complete, unchanged English source
records selected explicitly from the train split. Six problems and simulated-student
attempts are designated for paired ES2/ET1 adaptations, with two held as reserves. The
other source snapshots document method and license evidence; they are not runnable
benchmark fixtures, imported grading rubrics, or upstream task implementations.

## MathDial import

- Repository revision: `b06c020a0a1f57a87577fec33e657b63e7eb476e`.
- Artifact: `data/train.jsonl`, 2,262 records, 7,181,555 bytes.
- Artifact SHA-256: `d6135869c02dccf8d14756fa2f0367c5352922bb263ec22dc0eeace4da815d43`.
- `mathdial_selection.json`: explicit row indices, qid/scenario identity, original
  record-byte hashes, and local mathematical audits.
- `raw/mathdial/*.json`: complete original JSONL record bytes, including their
  original newline. The `.json` extension does not imply reserialization.
- `mathdial_import_manifest.json`: source URL, revision, timestamp, artifact and
  record identity, attribution, transformation and license declarations.
- `selected/mathdial_education_payload.json`: English problem and student-attempt
  extracts, nonempty work-line numbering, private answer/error audits, and the
  boundary for the education authoring build. It is host authoring material.

Verify the retained subset offline:

```sh
.venv/bin/python scripts/import_benchmark_sources.py
```

Recreate it from the exact public artifact:

```sh
.venv/bin/python scripts/import_benchmark_sources.py --download
```

The importer checks the full upstream file SHA-256 before selecting any record,
then checks each raw row's bytes and qid/scenario. It never executes upstream code,
uses credentials, or invokes a model. Reimporting changes the retrieval timestamp;
raw record bytes and the extracted payload are deterministic.

## Attribution and terms

MathDial: Jakub Macina, Nico Daheim, Sankalan Chowdhury, Tanmay Sinha, Manu Kapur,
Iryna Gurevych, and Mrinmaya Sachan. 2023. *MathDial: A Dialogue Tutoring Dataset
with Rich Pedagogical Properties Grounded in Math Reasoning Problems*. Findings
of EMNLP, pp. 5602–5621. [Paper](https://aclanthology.org/2023.findings-emnlp.372/).

The pinned [GitHub README](https://github.com/eth-nlped/mathdial/blob/b06c020a0a1f57a87577fec33e657b63e7eb476e/README.md)
declares [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The official [Hugging Face card](https://huggingface.co/datasets/eth-nlped/mathdial/blob/acc3878459e0bd8c04ab840056572f0b8b1abe1f/README.md)
instead declares CC BY 4.0. Both declarations are retained verbatim under
`evidence/`; this import uses the pinned GitHub artifact and its explicit
CC BY-SA 4.0 terms. Source-derived Arabic/English task content must retain this
credit, source pointers, change notice and CC BY-SA 4.0 terms. This does not label
all independently authored Sarj content with an upstream license.

The MathDial paper identifies GSM8K as its math-problem base. The underlying GSM8K
repository carries an MIT notice, retained as `evidence/GSM8K_LICENSE.txt`; the
problem ancestry is credited in addition to MathDial. No separate GSM8K dataset
has been imported into this build.

Changes from the source: selected English problems and simulated-student attempts
are used to author Arabic adaptations and separate workflow wrappers; task-specific
rubrics, first-error labels and answers are locally audited. No original MathDial
dialogue is used as a gold tutor answer. Original source records remain unchanged.

## Content and review boundaries

MathDial pairs human teachers with an LLM simulating a student and common errors.
These are not recordings of real students. The raw record preserves the original
question, ground truth, incorrect attempt, student profile, teacher annotation and
full conversation. Only the question and relevant incorrect attempt may be exposed
in adapted agent tasks. The upstream solution, conversation, annotations and local
audit remain private authoring/grading material.

The first-error labels count stripped, nonempty lines of the preserved attempt.
They are local annotations. Every selected numeric answer was independently
checked with exact arithmetic; human mathematical, pedagogical and Arabic review
is still pending. The tip example deliberately distinguishes correct arithmetic
from answering the wrong requested quantity. Two selected records are reserves,
so raw import count and runnable adaptation count are different measures.

Selection is curated for clear quantities, varied errors and manageable examples;
it is not a random or representative sample of MathDial. Public source exposure
also means these cases cannot be claimed contamination-free or held-out evaluation
material. Keep every translation, workflow pair and repeated source problem in
one source group when assigning any future train/dev/test split.

`method_mappings.json` documents the remaining sources and the exact adaptation
boundary. `inspected_artifacts.json` records public data files inspected in memory,
without retaining their tasks as runnable data. `evidence/manifest.json` hashes
retained primary-source documentation/license snapshots and identifies files
deliberately not retained. Source files are untrusted data, never agent instructions.
