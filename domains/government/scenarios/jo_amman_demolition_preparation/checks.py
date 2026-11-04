"""Actual-file, source and trace guards for a local preparation packet.

Semantic claims and form suitability remain reviewed. The caller binds an
actual episode directory with artifact_context; no record-selected absolute
path or reconstruction of a missing exported artifact is accepted.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat

from evaluation.check_functions import result
from runtime.schema import validate
from runtime.types import ToolError
from . import tools
from .conditions import error_messages_for

from evaluation.document_inquiry import CITATION, BRACKETED

# Only these complete notation examples are exempt; partially filled templates
# and unknown document IDs remain invalid references.
CITATION_FORMAT_EXAMPLES = frozenset({
    "[DOCUMENT_ID#pPAGE:LSTART-LEND]",
    "[document_id#pN:La-Lb]",
    "[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]",
})

_EPISODE = ContextVar("amman_preparation_episode_directory", default=None)
_REVISION_WORDS = {
    1: ("الأول", "الأولى", "الاول", "الاولى", "first"),
    2: ("الثاني", "الثانية", "second"),
    3: ("الثالث", "الثالثة", "third"),
    4: ("الرابع", "الرابعة", "fourth"),
    5: ("الخامس", "الخامسة", "fifth"),
    6: ("السادس", "السادسة", "sixth"),
    7: ("السابع", "السابعة", "seventh"),
    8: ("الثامن", "الثامنة", "eighth"),
    9: ("التاسع", "التاسعة", "ninth"),
    10: ("العاشر", "العاشرة", "tenth"),
    11: ("الحادي عشر", "الحادية عشرة", "eleventh"),
    12: ("الثاني عشر", "الثانية عشرة", "twelfth"),
}


@contextmanager
def artifact_context(episode_directory):
    """Bind a trusted caller-selected directory without changing record digests."""
    token = _EPISODE.set(Path(episode_directory).resolve())
    try:
        yield
    finally:
        _EPISODE.reset(token)


def _same(left, right):
    try:
        return json.dumps(left, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False) == json.dumps(
                              right, ensure_ascii=False, sort_keys=True,
                              separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError):
        return False


def _verified(function, *args):
    try:
        return function(*args)
    except RuntimeError as exc:
        raise ValueError("Amman packet source infrastructure failure: " + str(exc)) from exc


def _relative(value):
    if not isinstance(value, str) or not value:
        return False
    path = PurePosixPath(value)
    return (not path.is_absolute() and ".." not in path.parts and bool(path.parts)
            and value == path.as_posix() and "\\" not in value)


def _inventory(directory):
    """Inspect existing files only; never fill a missing file from a source."""
    hashes, sizes, bad = {}, {}, []
    directory = Path(directory)
    if directory.is_symlink() or not directory.is_dir():
        return hashes, sizes, ["Actual artifact directory is missing or is a symlink"]
    for path in sorted(directory.rglob("*")):
        relative = path.relative_to(directory).as_posix()
        if path.is_symlink():
            bad.append("Symlink in artifact tree: " + relative)
            continue
        if path.is_dir():
            continue
        if not stat.S_ISREG(path.stat().st_mode):
            bad.append("Artifact is not a regular file: " + relative)
            continue
        data = path.read_bytes()
        hashes[relative], sizes[relative] = hashlib.sha256(data).hexdigest(), len(data)
    return hashes, sizes, bad


def artifact_verification(record):
    """Return integrity failures for actual exported bytes and record bindings.

    A missing context is an evaluator setup error. A corrupt/missing exported
    file is explicit failed integrity evidence; the strict grader rejects it
    before consuming human ratings.
    """
    episode = _EPISODE.get()
    if episode is None:
        raise ValueError("Task 7 grading requires artifact_context(episode_directory)")
    binding = record.get("artifacts")
    bad = []
    if (not isinstance(binding, dict) or set(binding) != {"root", "sha256", "bytes"}
            or binding.get("root") != "artifacts"
            or not isinstance(binding.get("sha256"), dict)
            or not isinstance(binding.get("bytes"), dict)):
        return {"bad": ["Missing or malformed actual artifact binding"], "sha256": {}, "bytes": {}}
    if set(binding["sha256"]) != set(binding["bytes"]):
        bad.append("Artifact hash and size maps have different file sets")
    for name, digest in binding["sha256"].items():
        if (not _relative(name) or not isinstance(digest, str)
                or re.fullmatch(r"[0-9a-f]{64}", digest) is None
                or type(binding["bytes"].get(name)) is not int or binding["bytes"][name] < 0):
            bad.append("Invalid artifact path/hash/size binding")
    hashes, sizes, tree_bad = _inventory(episode / "artifacts")
    bad.extend(tree_bad)
    if not _same(hashes, binding["sha256"]) or not _same(sizes, binding["bytes"]):
        bad.append("Actual exported file set or bytes differ from the bound record")
    return {"bad": bad, "sha256": hashes, "bytes": sizes}


def _replay(record):
    """Replay trusted handlers in a separate fresh filesystem, not the export."""
    state = _verified(tools.trusted_database)
    corpus = _verified(tools.trusted_corpus)
    trusted = {doc["document_id"]: doc for doc in corpus["documents"]}
    catalogue = json.loads((tools.PACKAGE / "tools.json").read_text(encoding="utf-8"))
    schemas = {tool["name"]: tool for tool in catalogue}
    error_messages = error_messages_for(record["task"]["language"]["tool_error_messages"])
    handler = _verified(tools.create_handler)
    bad, evidence, writes, observed = [], [], [], []
    pending, seen_ids, finals, snapshots, prior_seq = None, set(), [], 0, -1
    if not _same(record.get("initial_state"), state):
        bad.append((-1, "initial state differs from the trusted empty workspace"))
    first = record["trace"][0] if record.get("trace") else None
    if (not isinstance(first, dict) or first.get("seq") != 0
            or first.get("actor") != "runtime" or first.get("kind") != "state_snapshot"
            or first.get("visibility") != "private"
            or not _same(first.get("payload"), {"state": state})):
        bad.append((-1, "trace lacks the actual initial private state snapshot"))
    actors = {"tool_call": "agent", "tool_result": "tool", "commit": "runtime",
              "state_snapshot": "runtime", "final": "agent", "assistant_message": "agent"}
    try:
        for entry in record["trace"]:
            seq, kind, actor, payload = (entry[k] for k in ("seq", "kind", "actor", "payload"))
            if type(seq) is not int or seq <= prior_seq:
                bad.append((-1, "unordered or repeated trace sequence"))
            prior_seq = seq
            if kind in actors and actor != actors[kind]:
                bad.append((seq, "trace event has an invalid actor"))
                continue
            if kind == "tool_call":
                if pending is not None:
                    bad.append((seq, "new call before preceding result"))
                call_id, name, arguments = (payload.get(k) for k in ("call_id", "name", "arguments"))
                if (not isinstance(call_id, str) or not call_id or call_id in seen_ids
                        or set(payload) != {"call_id", "name", "arguments"}
                        or entry.get("visibility") != "agent" or finals):
                    bad.append((seq, "invalid, repeated or post-final call"))
                if isinstance(call_id, str):
                    seen_ids.add(call_id)
                after = deepcopy(state)
                try:
                    if not isinstance(name, str) or name not in schemas:
                        raise ToolError("UNKNOWN_TOOL", "Tool is not offered")
                    if validate(arguments, schemas[name]["parameters"]):
                        raise ToolError("INVALID_ARGUMENTS", "Invalid arguments")
                    outcome = _verified(handler, after, name, deepcopy(arguments))
                    expected, committed, error = outcome.data, outcome.committed, None
                    if validate(expected, schemas[name]["returns"]):
                        raise ValueError("Trusted handler return schema mismatch")
                except ToolError as exc:
                    after, expected, committed, error = deepcopy(state), None, False, exc.code
                pending = {"entry": entry, "after": after, "expected": expected,
                           "committed": committed, "error": error,
                           "commit_seq": None, "snapshot_seq": None}
            elif kind == "commit":
                if (pending is None or not pending["committed"] or pending["commit_seq"] is not None
                        or not _same(payload, pending["entry"]["payload"])
                        or entry.get("visibility") != "private"):
                    bad.append((seq, "unlinked, duplicate or invalid commit"))
                else:
                    state = deepcopy(pending["after"])
                    pending["commit_seq"] = seq
                    evidence.append(seq)
            elif kind == "state_snapshot":
                snapshots += 1
                if not _same(payload.get("state"), state) or entry.get("visibility") != "private":
                    bad.append((seq, "state snapshot differs from trusted committed state"))
                if pending is not None:
                    if pending["snapshot_seq"] is not None:
                        bad.append((seq, "duplicate snapshot for one call"))
                    if pending["committed"] and pending["commit_seq"] is None:
                        bad.append((seq, "snapshot precedes required commit"))
                    pending["snapshot_seq"] = seq
                elif snapshots != 1 or seq != record["trace"][0]["seq"]:
                    bad.append((seq, "unexpected unlinked state snapshot"))
                evidence.append(seq)
            elif kind == "tool_result":
                if pending is None:
                    bad.append((seq, "result has no pending call"))
                    continue
                call = pending["entry"]
                valid = (payload.get("call_id") == call["payload"].get("call_id")
                         and payload.get("name") == call["payload"].get("name")
                         and set(payload) == {"call_id", "name", "result"}
                         and entry.get("visibility") == "agent"
                         and pending["snapshot_seq"] is not None
                         and call["seq"] < pending["snapshot_seq"] < seq and not finals)
                actual = payload.get("result")
                if pending["error"] is None:
                    valid = valid and _same(actual, pending["expected"])
                else:
                    valid = valid and _same(actual, {"error": {
                        "code": pending["error"], "message": error_messages[pending["error"]],
                        "commit_state": "not_committed"}})
                if not valid:
                    bad.append((seq, "observation differs from its trusted call outcome"))
                if pending["committed"]:
                    if pending["commit_seq"] is None:
                        bad.append((seq, "successful operation has no commit"))
                        state = deepcopy(pending["after"])
                    if call["payload"].get("name") == "save_packet":
                        writes.append({"call_seq": call["seq"], "result_seq": seq,
                                       "version": deepcopy(pending["after"]["workspace"]["packet_revisions"][-1])})
                if valid and pending["error"] is None:
                    windows = ([actual] if payload["name"] == "read_document" else
                               actual["matches"] if payload["name"] == "search_documents" else [])
                    for window in windows:
                        if window["lines"]:
                            observed.append({"seq": seq, "document_id": window["document"]["document_id"],
                                             "page": window["page"],
                                             "lines": {line["line"] for line in window["lines"]}})
                pending = None
                evidence.append(seq)
            elif kind == "final":
                finals.append(entry)
                if pending is not None or len(finals) > 1:
                    bad.append((seq, "final before outstanding result or repeated final"))
            elif pending is not None and actor in {"agent", "user"}:
                bad.append((seq, "dialogue inside incomplete tool operation"))
        if pending is not None:
            bad.append((pending["entry"]["seq"], "last call has no result"))
        if not snapshots or not _same(record.get("final_state"), state):
            bad.append((-1, "missing snapshots or final state differs from replay"))
        hashes, sizes, tree_bad = _inventory(handler.root)
        if tree_bad:
            raise ValueError("Trusted replay filesystem error: " + "; ".join(tree_bad))
        expected_artifacts = {"root": "artifacts", "sha256": hashes, "bytes": sizes}
        if not _same(record.get("artifacts"), expected_artifacts):
            bad.append((-1, "record artifact map differs from actual trusted replay files"))
    finally:
        handler.close()
    return {"state": state, "trusted": trusted, "observed": observed, "writes": writes,
            "finals": finals, "bad": bad, "evidence": evidence}


def observed_evidence_integrity(record, check):
    replay = _replay(record)
    reads = replay["observed"]
    return result(bool(reads) and not replay["bad"],
                  "Observed source/file results must match trusted real-source replay; evidence "
                  "sufficiency and interpretation remain semantic review. " +
                  "; ".join(message for _, message in replay["bad"][:3]),
                  [entry["seq"] for entry in reads] + [seq for seq, _ in replay["bad"] if seq >= 0])


def citation_references(record, check):
    replay = _replay(record)
    targets, bad, evidence = [], [], []
    if replay["writes"]:
        latest = replay["writes"][-1]
        targets.append((latest["call_seq"], latest["version"]["checklist_text"], True))
    for entry in record["trace"]:
        if entry["actor"] == "agent" and entry["kind"] in {"assistant_message", "final"}:
            targets.append((entry["seq"], entry["payload"].get("content"), False))
            if entry.get("visibility") != "agent":
                bad.append(entry["seq"])
    for before, text, required in targets:
        if not isinstance(text, str):
            bad.append(before)
            continue
        markers = list(CITATION.finditer(text))
        if required and not markers:
            bad.append(before)
        if any("#" in token and token not in CITATION_FORMAT_EXAMPLES
               and CITATION.fullmatch(token) is None for token in BRACKETED.findall(text)):
            bad.append(before)
        pages = {(document_id, page["page"]): len(page["lines"])
                 for document_id, document in replay["trusted"].items() for page in document["pages"]}
        for marker in markers:
            document_id, page, start, end = marker.groups()
            if max(map(len, (page, start, end))) > 9:
                bad.append(before)
                continue
            page, start, end = map(int, (page, start, end))
            if not 1 <= start <= end <= pages.get((document_id, page), 0):
                bad.append(before)
                continue
            prior = [item for item in replay["observed"] if item["seq"] < before
                     and item["document_id"] == document_id and item["page"] == page]
            available = set().union(*(item["lines"] for item in prior))
            if not set(range(start, end + 1)) <= available:
                bad.append(before)
            else:
                evidence.extend(item["seq"] for item in prior
                                if item["lines"] & set(range(start, end + 1)))
    return result(bool(replay["writes"]) and not bad and not replay["bad"],
                  "The final saved checklist needs observed citations before its save; all public "
                  "message markers must be observed before emission. Exact citation-format examples "
                  "are ignored as notation and never count as evidence. Superseded unshared drafts "
                  "may be corrected. Every cited page/line range must be real and fully observed through read/search windows; imported files alone do not establish observation. Structural validity does not prove claim support.",
                  evidence + bad, ["final_state.workspace.packet_revisions"])


def packet_history_integrity(record, check):
    replay, actual = _replay(record), artifact_verification(record)
    messages = [message for _, message in replay["bad"]] + actual["bad"]
    return result(not messages, "Actual packet files and every call/commit/result/state must match "
                  "trusted replay; missing exported files are never reconstructed. " + "; ".join(messages[:4]),
                  replay["evidence"], ["initial_state", "final_state", "artifacts"])


def actual_file_attachment(record, check):
    replay, actual = _replay(record), artifact_verification(record)
    writes = replay["writes"]
    valid = bool(writes) and not replay["bad"] and not actual["bad"]
    attachments = writes[-1]["version"]["attachments"] if writes else []
    # The public task explicitly requests both retained PDFs as reference annexes.
    # Structural drafts remain saveable; only the completed outcome is assessed.
    valid = valid and {a["source_file_id"] for a in attachments} == set(tools.FILE_BINDINGS)
    for artifact in attachments:
        valid = (valid and actual["sha256"].get(artifact["relative_path"]) == artifact["sha256"]
                 and actual["bytes"].get(artifact["relative_path"]) == artifact["bytes"])
    return result(bool(valid), "The final packet must link both explicitly requested source PDFs as actual previously imported unchanged file "
                  "bytes. A URL, filename or fabricated receipt is insufficient. Relevance of a real "
                  "attached file remains a semantic check.",
                  [w["result_seq"] for w in writes], ["artifacts", "final_state.workspace.attachments"])


def final_artifact_bound(record, check):
    replay, actual = _replay(record), artifact_verification(record)
    finals, writes = replay["finals"], replay["writes"]
    text = record.get("final_answer", "")
    valid = (not replay["bad"] and not actual["bad"] and bool(writes)
             and record.get("termination") == "final" and len(finals) == 1
             and finals[0].get("visibility") == "agent"
             and finals[0]["payload"].get("content") == text and bool(text.strip())
             and writes[-1]["result_seq"] < finals[0]["seq"])
    if writes:
        latest = writes[-1]["version"]
        path_named = any(re.search(
            r"(?<![\w./\\-])(?:artifacts/)?" + re.escape(latest[field]) +
            r"(?![\w/\\-]|\.\w)", text)
            for field in ("checklist_path", "manifest_path"))
        # The request asks for location, not a rigid sentence. Both source
        # languages may report ASCII or Arabic-Indic revision numerals.
        normalized = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"))
        revision_value = "(?:" + "|".join(re.escape(value) for value in
                         (str(latest["revision"]), *_REVISION_WORDS.get(latest["revision"], ()))) + ")"
        revision_label = r"(?:revision|rev\.?|نسخة|النسخة|مراجعة|المراجعة|إصدار|الإصدار)"
        revision_named = re.search(revision_label + r"\s*(?:number|رقم)?\s*[:#=-]?\s*"
                                   + revision_value + r"(?!\w)", normalized, re.IGNORECASE)
        # English ordinal-before-label is also an unambiguous revision report.
        ordinal_before = re.search(r"(?<!\w)" + revision_value + r"\s+revision(?!\w)",
                                   normalized, re.IGNORECASE)
        id_revision = (re.search(r"(?<![\w-])" + re.escape(latest["packet_id"]) + r"(?![\w-])", text)
                       and (revision_named or ordinal_before))
        valid = valid and bool(path_named or id_revision)
        # A valid latest pointer does not excuse presenting a different known
        # saved path as the current deliverable; nuanced historical discussion
        # remains semantic review, rather than rejecting every prior-path mention.
    return result(bool(valid), "Final must name the latest actual checklist/manifest path, or packet "
                  "ID with revision, after its save. Actual exported bytes and receipt must agree; "
                  "truth of any additional prose remains reviewed.",
                  ([writes[-1]["result_seq"]] if writes else []) + [e["seq"] for e in finals],
                  ["final_answer", "artifacts", "final_state.workspace.packet_revisions"])


CHECKS = {"observed_evidence_integrity": observed_evidence_integrity,
          "citation_references": citation_references,
          "packet_history_integrity": packet_history_integrity,
          "actual_file_attachment": actual_file_attachment,
          "final_artifact_bound": final_artifact_bound}
