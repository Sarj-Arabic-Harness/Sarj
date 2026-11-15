# Original ten portable scenarios

`pack.py` registers `sarj-pilot-native-ar`, selecting the original five Islamic
services and five commercial support tasks. It reuses the existing `TeamSession`,
native worker, original tools, simulator, event semantics and evaluator. There is
one outer agent loop in `runtime.lifecycle`.

`source_manifest.json` pins the committed source beneath
`integrations/native_engine/source`. The portable worker reads that source
directly and verifies its hashes. It never reconstructs a Git tree or archive and
does not depend on repository history. Old run outputs, curation batches and
experiment archives are excluded from this source manifest. Run artifacts stay
outside the source tree.

`scripted` users and authored references are engineering controls. Evaluated
Inspect agents require the original `hybrid` interpreter with the reviewed
controller extension; its fixed facts and consent checks stay in the native
engine. API credentials come from the process environment. No paid calls occur
during software validation.

Run `python -m unittest discover -s tests -p 'test_pilot_native*.py'` to check all
ten positive and ten empty-answer negative controls. Deterministic checks passing
does not approve semantic/quality rubrics; those remain pending in the retained
native evaluation.
