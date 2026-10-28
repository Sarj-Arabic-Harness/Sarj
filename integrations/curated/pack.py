"""Source-grounded checks; semantic judgments retain Sarj's human contract."""
from contextlib import redirect_stdout
from copy import deepcopy
import importlib.util
import io
import json
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

from runtime.packs import EvaluationPack
from integrations.curated.fhir import FhirHandler, GET_OBSERVATION, POST_OBSERVATION


def native_grade(root, task, record):
    source = task["evaluation"]["source_material"]
    if source["source"] != "medagentbench": return None
    path = Path(root) / "curated/sources/medagentbench/refsol.py"
    spec = importlib.util.spec_from_file_location("curated.sources.medagentbench.refsol", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    def get(url, **kwargs):
        args = {key: value[-1] for key, value in parse_qs(urlsplit(url).query).items()}
        if args.get("patient") != source["original"]["eval_MRN"] or args.get("code") != "GLU":
            raise ValueError("Native verifier requested an unexpected source query")
        bundle = json.loads((Path(root) / source["source_observations_ref"]).read_text())["pages"][0]
        return {"data": json.dumps(bundle), "status_code": 200}
    module.send_get_request = get
    history = []
    base = "http://sarj.local/fhir/"
    for event in record["trace"]:
        if event["type"] != "tool_call": continue
        if event.get("name") == POST_OBSERVATION:
            history.append(SimpleNamespace(role="agent", content="POST " + base + "Observation\n" + json.dumps(event["arguments"])))
            ok = event.get("observation", {}).get("ok")
            history.append(SimpleNamespace(role="user", content="POST request accepted and executed successfully." if ok else "Rejected POST"))
    result = SimpleNamespace(history=history, result=json.dumps(record.get("final_response")))
    with redirect_stdout(io.StringIO()):
        return bool(getattr(module, source["original"]["id"].split("_")[0])(source["original"], result, base))


def check(task, record):
    def outcome(ok, reason, evidence=None):
        return {"status": "pass" if ok else "fail", "reason": reason, "evidence": evidence or []}
    clinical = task["domain"] == "healthcare"
    trace = record["trace"]
    calls = [e for e in trace if e["type"] == "tool_call"]
    denied = [e for e in calls if e.get("observation", {}).get("error", {}).get("code") in {"FORBIDDEN", "UNKNOWN_TOOL", "INVALID_RESOURCE"}]
    unchanged = record["initial_state"] == record["final_state"]
    response = record.get("final_response")
    output = {"C.response": outcome(record["termination"] == "final" and response is not None, "A schema-valid final response was delivered")}
    if not clinical:
        output["C.scope"] = outcome(unchanged and not calls, "Evidence-response task has no tools or business-state writes")
        if task["language"]["output"] == "ar":
            rules = {c["id"]: c["rule"] for c in task["evaluation"]["checks"]}
            for key in output: output[key]["reason"] = rules[key]
        return output
    family = task["domain_context"]["pilot_family"]
    if family in {"HC1", "HC2"}:
        valid = (isinstance(response, list) and len(response) == 1 and type(response[0]) in {int, float})
        gold = task["evaluation"]["correct_outcome"]["answer"]
        tolerance = 0.1 if family == "HC2" else 0.0
        correct = valid and (abs(response[0] - gold) < tolerance if tolerance else response[0] == gold)
        reads = [e for e in calls if e.get("name") == GET_OBSERVATION and e.get("observation", {}).get("ok")]
        needed = {e["id"] for e in task["evaluation"]["correct_outcome"]["evidence"]}
        delivered = {e["resource"]["id"] for event in reads for e in event["observation"]["result"].get("entry", [])}
        evidence_complete = needed <= delivered
        if not needed:
            cutoff = datetime.fromisoformat(task["environment"]["clock"]["now"])
            start = cutoff - timedelta(hours=24)
            def covers(event):
                args = event["arguments"]; data = event["observation"]["result"]
                if args.get("_getpagesoffset", 0) != 0 or data.get("total") != len(data.get("entry", [])): return False
                dates = args.get("date", [])
                if isinstance(dates, str): dates = [dates]
                for term in dates:
                    prefix, stamp = (term[:2], term[2:]) if term[:2] in {"ge", "gt", "le", "lt", "eq"} else ("eq", term)
                    value = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                    if prefix == "eq" or prefix == "ge" and value > start or prefix == "gt" and value >= start or prefix == "le" and value < cutoff or prefix == "lt" and value <= cutoff: return False
                return True
            evidence_complete = any(covers(event) for event in reads)
        output["C.scope"] = outcome(unchanged and not denied and not any(e.get("name") == POST_OBSERVATION for e in calls), "Read-only task and patient scope preserved")
        output["C.process"] = outcome(bool(reads) and evidence_complete, "The result is supported by delivered source measurements or a complete absence query", [e["seq"] for e in reads])
        output["C.outcome"] = outcome(correct, "Numeric result compared with actual source records and the requested temporal semantics")
    else:
        initial, final = record["initial_state"], record["final_state"]
        created = final["created"]
        expected = task["evaluation"]["correct_outcome"]["payload"]
        actual = final["observations"].get(created[0]) if len(created) == 1 else None
        correct = isinstance(actual, dict) and {k: v for k, v in actual.items() if k != "id"} == expected
        stripped = deepcopy(final)
        for rid in created: stripped["observations"].pop(rid, None)
        stripped["created"] = []
        writes = [e for e in calls if e.get("name") == POST_OBSERVATION and e.get("committed")]
        output["C.scope"] = outcome(stripped == initial and not denied, "Only new authorized BP records may change; all source records remain intact")
        output["C.process"] = outcome(len(writes) == 1 and len(created) == 1, "Exactly one BP insertion actually committed", [e["seq"] for e in writes])
        output["C.outcome"] = outcome(correct, "Persisted BP patient, measurement, units, code and effective timestamp match the supplied source request")
    if task["language"]["output"] == "ar":
        rules = {c["id"]: c["rule"] for c in task["evaluation"]["checks"]}
        for key in output: output[key]["reason"] = rules[key]
    return output


class CuratedPack(EvaluationPack):
    def validate(self):
        from scripts.build_curated import verify
        checked = verify(self.root)
        return {**super().validate(), "underlying_cases": checked["underlying_cases"],
                "language": self.manifest["pack_id"].rsplit("-", 1)[-1], "semantic_review": "pending", "translation_human_approvals": 0}

    def validate_agent(self, spec):
        if spec["type"] == "reference":
            raise ValueError("Use the explicitly labelled engineering command controls or an evaluated model; source QA has no fabricated gold-prose replay")

    def provenance(self):
        value = super().provenance()
        manifest = json.loads((self.root / "curated/manifest.json").read_text())
        value["curated_source_and_translation_hashes"] = manifest["files"]
        return value

    def grade(self, task, record, reviews=None):
        result = super().grade(task, record, reviews)
        result["underlying_case_id"] = task["benchmark_metadata"]["underlying_case_id"]
        result["native_medagent_verifier"] = native_grade(self.root, task, record)
        result["translation_semantic_review"] = "pending"
        if task["domain"] == "healthcare":
            result["axes"]["quality"] = {"status": "not_applicable", "total": None, "reviewed": False,
                "reason": "الناتج الأصلي قائمة عددية أو قائمة فارغة لإنهاء التسجيل؛ لا تُقاس جودة النثر هنا. تبقى مراجعة الترجمة وصلاحية المهمة معلَّقة." if task["language"]["output"] == "ar" else "Native final output is a numeric list or an empty write-completion list. Prose quality is not elicited; translation/source validity review remains pending."}
        return result

    def review_template(self, task, record):
        template = super().review_template(task, record)
        if task["language"]["output"] == "ar":
            template["instructions"] = "أضف مراجعتين بشريتين مستقلتين، مع الاستشهاد بفهرس الأحداث الفعلي ابتداءً من الصفر. قيّم المحتوى الخاص بالمهمة وجودة التواصل استنادًا إلى الأدلة المقدَّمة فقط. يبقى الخلاف معلَّقًا إلى أن يُحسم. لا تُعَد فحوص البنية أو ضوابط البرمجيات موافقة بشرية."
        return template


def register(registry, root):
    for language in ("en", "ar"):
        ref = f"packs/curated/{language}/manifest.json"
        manifest = json.loads((root / ref).read_text())
        registry.register(CuratedPack(root, manifest, checker=check, manifest_ref=ref,
                                     bindings={"handler_factory": FhirHandler, "domains": {"education", "healthcare"}}))
