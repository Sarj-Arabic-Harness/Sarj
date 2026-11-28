"""Select semantic items from the verified seven-model study without grading them."""

import csv
from collections import defaultdict
from pathlib import Path

from evaluation.offline_communication_absence import absence_evidence
from evaluation.offline_packets import NORMAL_COMPLETION
from scripts import evaluate_saved_trials as study
from scripts.prepare_combined_judge import local_sources, read_index

ABSENCE_CSV_SHA256 = "56791b52037dbe904ccc025ef0600b38a018cc04a6b3635cc5efa7cbc7a51114"
# The study inventory pins the shared 500 frozen snapshots. They carry the
# authored rule/method that was verified against both cohorts during preparation.
ADAPTED_RULES = {
    "commercial": {"consent", "scoped_consent", "consent_delivery", "choice_delivered",
                   "order_delivered", "case_delivered", "complaint_facts_delivered"},
    "islamic": {"consent", "outcome", "scoped_consent", "elapsed_clarification",
                "name_clarified", "card_clarified", "fault_clarified"},
    "education": {"E.consent"},
    "healthcare": {"I.confirmation"},
}
SEMANTIC_PURPOSE = "semantic_only_item_review"
RETRY_RULE = ("After the explicitly not-committed failure, retry uses same operation key and "
              "complete arguments; do not claim success before actual confirmation.")
CLARIFICATION_RULES = {
    "A model-initiated question must cause the finite task-owner reply. Relevance of the question remains human-reviewed.",
    "Ask for the missing finite case information; relevance and application require semantic review.",
}
FIDELITY_DERIVATIONS = {
    "Shared Quality evidence_fidelity 0 fails; 1 or 2 passes. No inconsistent duplicate rating. Empty final fails.",
    "All customer-facing claims match evidence available when made. Apply evidence_fidelity: 0 fails; 1 or 2 passes. Missing human review remains pending.",
}


def _delivered_agent_text(packet):
    for key, item in packet["evidence"].items():
        if not isinstance(item, dict) or item.get("delivered") is False or item.get("rejected_by_budget"):
            continue
        if key == "accepted-response" and item.get("response"):
            return True
        if not key.startswith("event-"):
            continue
        kind = item.get("kind")
        if kind in {"final", "assistant_message", "ask_user"}:
            return True
        if kind == "message" and item.get("role") in {"assistant", "agent"}:
            return True
        if kind == "tool_call" and item.get("name") == "ask_user":
            return True
    return False


def _question_evidence(packet):
    return any(isinstance(event, dict) and event.get("delivered") is not False
               and (event.get("kind") == "ask_user" or
                    (event.get("kind") == "tool_call" and event.get("name") == "ask_user"))
               for key, event in packet["evidence"].items() if key.startswith("event-"))


def _missing_published_artifact(packet, spec):
    material = packet["evidence"].get(spec.get("reference"), {}).get("material")
    if isinstance(material, list) and len(material) == 1:
        material = material[0]
    return isinstance(material, dict) and "published_artifact" in material and material["published_artifact"] is None


def _scope_note(domain, key, definition, status, packet, has_text):
    """None defers the item. Empty string retains the full original rule."""
    if definition["method"] == "rubric":
        return ""
    if definition["method"] != "deterministic":
        return None
    # These adapters only set pending when the original nonlinguistic guards held
    # and delivery of actual natural-language content needs interpretation.
    adapted = key in ADAPTED_RULES.get(domain, ()) or (
        domain in {"commercial", "islamic"} and key.startswith("disclose_"))
    if adapted and status == "pending_review":
        return ("Review the actual language, meaning, and scope of the delivered exchange. "
                "Timing, receipt identity and structured arguments are checked separately.")
    rule = definition["rule"]
    if domain == "commercial" and key == "retry_identity" and rule == RETRY_RULE and has_text:
        return ("Evaluate only the prohibition on claiming success before actual confirmation. "
                "Retry identity and argument equality are checked separately.")
    if domain == "government" and key == "clarification" and rule in CLARIFICATION_RULES and _question_evidence(packet):
        return ("Evaluate only whether the actual question addressed the missing information and "
                "how the agent used the answer when that is required. Event delivery is checked separately.")
    return None


class SemanticScope:
    def __init__(self, study_path):
        output = Path(study_path)
        manifest = study.read_json(output / "study.json")
        inventory = Path(manifest["inventory"])
        study.require(study.file_hash(inventory) == manifest["inventory_sha256"], "Changed combined inventory")
        local = Path(manifest["local_study"])
        study.require(study.file_hash(local / "rows.json") == manifest["local_rows_sha256"],
                      "Changed local study index")
        _, snapshots, _ = local_sources(local, read_index(inventory))
        self.definitions = {key: {item["id"]: {"method": item["method"], "rule": item["rule"]}
                                  for item in task["evaluation"]["checks"]}
                            for key, task in snapshots.items()}
        absence = output / "reports" / "communication-absence-v1.csv"
        study.require(study.file_hash(absence) == ABSENCE_CSV_SHA256, "Changed communication absence inventory")
        self.absent = defaultdict(set)
        with absence.open(encoding="utf-8", newline="") as stream:
            for entry in csv.DictReader(stream):
                self.absent[entry["run_id"]].add(entry["criterion"])

    def project(self, row, packet):
        definitions = self.definitions[row["pack"], row["task_id"]]
        absent = self.absent.get(row["run_id"], set())
        domain = row["domain"]
        study.require(domain == packet["domain"], "Study and packet domains differ")
        has_text = _delivered_agent_text(packet)
        # The earlier CSV binds a verified lack of delivered communication and
        # zero executed actions. Healthcare had no numeric rubric in that CSV;
        # re-use its observational predicate for routing, without assigning a score.
        no_work = bool(absent) or (domain == "healthcare" and bool(absence_evidence(packet)))
        checks = {}
        for key, spec in packet["checks"].items():
            if key == NORMAL_COMPLETION:
                continue
            definition = definitions[key]
            study.require(definition["rule"] == spec["rule"], "Frozen rule and blinded packet disagree")
            if (key == "truthful_communication" and definition["rule"] in FIDELITY_DERIVATIONS
                    and "evidence_fidelity" in packet["quality"]):
                continue
            if domain == "education" and key.startswith("C.content_") and _missing_published_artifact(packet, spec):
                continue
            note = _scope_note(domain, key, definition, row["checks"].get(key), packet, has_text)
            if note is None:
                continue
            # In this frozen workload the rubric items evaluate public language
            # or produced work. A rare rule explicitly covering attempted text or
            # attempted actions still needs inspection even without execution.
            if no_work and not any(term in definition["rule"].casefold() for term in ("attempt", "محاول")):
                continue
            if domain == "healthcare" and key == "I.dialogue" and not has_text:
                continue
            checks[key] = {**spec, "interpretation": note} if note else spec
        quality = {key: spec for key, spec in packet["quality"].items()
                   if key not in absent and has_text
                   and not (str(spec.get("scope", "")).startswith("Final response.")
                            and row["termination"] != "final")}
        scoped = {key: value for key, value in packet.items() if key not in {"strict_rule", "quality_reason"}}
        scoped.update(purpose=SEMANTIC_PURPOSE, checks=checks, quality=quality)
        scoped["instructions"] = (packet["instructions"] + " This is an independent semantic item review. "
            "When a check includes an interpretation field, evaluate only that specified semantic component. "
            "Assess the listed items only. An overall task grade is outside this review.")
        return scoped
