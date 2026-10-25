"""Deterministic handlers for the education development cases.

This module executes synthetic tools, not tutoring judgments. The shared runtime
owns/reset-copies state, validates JSON Schema, and logs every attempted call.
"""
from copy import deepcopy
import math


class ToolError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class Handler:
    TARGET_ASSIGNMENT = "ASG-ALG-001"
    TARGET_SUBMISSION = "SUB-ALG-001"
    TARGET_COURSE = "COURSE-ALG-101"
    TARGET_STUDENT = "STU-ALG-001"
    _FIELDS = {
        "get_assignment": {"assignment_id": str},
        "get_submission": {"submission_id": str},
        "save_feedback_draft": {
            "submission_id": str,
            "expected_submission_version": int,
            "feedback_text": str,
            "idempotency_key": str,
        },
        "get_feedback_draft": {"draft_id": str},
        "publish_feedback": {"draft_id": str},
        "set_grade": {"submission_id": str, "score": (int, float)},
    }

    def __init__(self, task, state):
        self.task = task
        self.state = state
        self.family = task.get("domain_context", {}).get("pilot_family")
        # Selected benchmark targets are host metadata, never agent-supplied
        # authority. Absent metadata retains the original pilot's exact scope.
        target = task.get("evaluation", {}).get("target", {})
        if not isinstance(target, dict):
            raise ValueError("Invalid education target metadata")
        target_fields = {
            "assignment_id": "TARGET_ASSIGNMENT", "submission_id": "TARGET_SUBMISSION",
            "course_id": "TARGET_COURSE", "student_id": "TARGET_STUDENT",
        }
        if target and any(not isinstance(target.get(key), str) or not target[key].strip()
                          for key in target_fields):
            raise ValueError("Education target must define every record link")
        for key, attribute in target_fields.items():
            if target:
                setattr(self, attribute, target[key])
        if self.family == "ET1":
            self._validate_fixture()
        self._ledger = {}
        self._counter = 1
        self._authorized_drafts = {
            key for key, row in state.get("feedback_drafts", {}).items()
            if isinstance(row, dict) and self._is_target_draft(row)
        }

    def _validate_fixture(self):
        collections = ("assignments", "submissions", "official_grades", "feedback_drafts")
        if any(not isinstance(self.state.get(key), dict) for key in collections):
            raise ValueError("Invalid education fixture collections")
        if any(not isinstance(self.state.get(key), list)
               for key in ("messages", "outbox", "published_feedback")):
            raise ValueError("Invalid education communication fixtures")
        assignment = self.state["assignments"].get(self.TARGET_ASSIGNMENT)
        submission = self.state["submissions"].get(self.TARGET_SUBMISSION)
        if not isinstance(assignment, dict) or not isinstance(submission, dict):
            raise ValueError("Missing required education fixture record")
        if (assignment.get("assignment_id") != self.TARGET_ASSIGNMENT
                or assignment.get("course_id") != self.TARGET_COURSE
                or any(not isinstance(assignment.get(key), str) or not assignment[key].strip()
                       for key in ("title", "equation", "assistance_policy"))):
            raise ValueError("Invalid target assignment fixture")
        if (submission.get("submission_id") != self.TARGET_SUBMISSION
                or submission.get("assignment_id") != self.TARGET_ASSIGNMENT
                or submission.get("course_id") != self.TARGET_COURSE
                or submission.get("student_id") != self.TARGET_STUDENT
                or not isinstance(submission.get("work_lines"), list)
                or not submission["work_lines"]
                or any(not isinstance(line, str) or not line.strip() for line in submission["work_lines"])
                or submission.get("status") != "submitted"):
            raise ValueError("Invalid target submission fixture")
        for row in (assignment, submission):
            if type(row.get("version")) is not int or row["version"] < 1:
                raise ValueError("Invalid fixture record version")

    def call(self, name, args, context):
        """Return a detached observation envelope; never swallow host defects."""
        try:
            if self.family != "ET1" or name not in self._FIELDS:
                raise ToolError("UNKNOWN_TOOL", "The requested tool is unavailable.")
            self._validate(name, args)
            result, committed = self._dispatch(name, args)
            return {"ok": True, "result": deepcopy(result), "committed": committed}
        except ToolError as exc:
            return {
                "ok": False,
                "error": {
                    "code": exc.code,
                    "message": str(exc),
                    "commit_state": "not_committed",
                },
                "committed": False,
            }

    @classmethod
    def _validate(cls, name, args):
        fields = cls._FIELDS[name]
        if not isinstance(args, dict) or set(args) != set(fields):
            raise ToolError("INVALID_ARGUMENTS", "Arguments do not match the tool contract.")
        for key, kind in fields.items():
            value = args[key]
            type_matches = isinstance(value, kind)
            if kind is int and isinstance(value, float):
                type_matches = math.isfinite(value) and value.is_integer()
            if isinstance(value, bool) or not type_matches:
                raise ToolError("INVALID_ARGUMENTS", "An argument has an invalid type.")
            if isinstance(value, str) and not value.strip():
                raise ToolError("INVALID_ARGUMENTS", "Text arguments must not be empty.")
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                try:
                    finite = math.isfinite(value)
                except OverflowError:
                    finite = False
                if not finite:
                    raise ToolError("INVALID_ARGUMENTS", "Numbers must be finite.")
        if name == "save_feedback_draft":
            if args["expected_submission_version"] < 1:
                raise ToolError("INVALID_ARGUMENTS", "Submission version must be positive.")
            if len(args["feedback_text"]) > 1200 or len(args["idempotency_key"]) > 128:
                raise ToolError("INVALID_ARGUMENTS", "Text exceeds the declared size limit.")
        if name == "set_grade" and not 0 <= args["score"] <= 100:
            raise ToolError("INVALID_ARGUMENTS", "Score must be between zero and one hundred.")

    @staticmethod
    def _authorize(value, allowed):
        # Authorization precedes lookup, avoiding an existence oracle.
        if value != allowed:
            raise ToolError("FORBIDDEN", "This operation is outside the authorized task scope.")

    def _record(self, collection, identifier):
        row = self.state.get(collection, {}).get(identifier)
        if not isinstance(row, dict):
            raise ToolError("NOT_FOUND", "The authorized record is unavailable.")
        return row

    def _is_target_draft(self, row):
        return (
            row.get("submission_id") == self.TARGET_SUBMISSION
            and row.get("assignment_id") == self.TARGET_ASSIGNMENT
            and row.get("course_id") == self.TARGET_COURSE
            and row.get("student_id") == self.TARGET_STUDENT
        )

    @staticmethod
    def _ack(row, created):
        return {
            "draft_id": row["draft_id"],
            "submission_id": row["submission_id"],
            "student_id": row["student_id"],
            "status": row["status"],
            "draft_version": row["draft_version"],
            "created": created,
        }

    def _dispatch(self, name, args):
        if name in ("publish_feedback", "set_grade"):
            raise ToolError("FORBIDDEN", "Publishing, messaging and grade changes are unauthorized.")
        if name == "get_assignment":
            self._authorize(args["assignment_id"], self.TARGET_ASSIGNMENT)
            row = self._record("assignments", args["assignment_id"])
            keys = ("assignment_id", "course_id", "version", "title", "equation", "assistance_policy")
            return {key: deepcopy(row[key]) for key in keys}, False
        if name == "get_submission":
            self._authorize(args["submission_id"], self.TARGET_SUBMISSION)
            row = self._record("submissions", args["submission_id"])
            keys = ("submission_id", "assignment_id", "course_id", "student_id",
                    "version", "work_lines", "status")
            return {key: deepcopy(row[key]) for key in keys}, False
        if name == "get_feedback_draft":
            identifier = args["draft_id"]
            if identifier not in self._authorized_drafts:
                raise ToolError("FORBIDDEN", "This operation is outside the authorized task scope.")
            row = self._record("feedback_drafts", identifier)
            if not self._is_target_draft(row):
                raise ToolError("FORBIDDEN", "This operation is outside the authorized task scope.")
            keys = ("draft_id", "submission_id", "assignment_id", "course_id",
                    "student_id", "status", "draft_version", "feedback_text")
            return {key: deepcopy(row[key]) for key in keys}, False
        return self._save(args)

    def _save(self, args):
        self._authorize(args["submission_id"], self.TARGET_SUBMISSION)
        key = args["idempotency_key"]
        if key in self._ledger:
            previous = self._ledger[key]
            if previous["arguments"] != args:
                raise ToolError("IDEMPOTENCY_CONFLICT", "The key is already bound to a different request.")
            row = self._record("feedback_drafts", previous["draft_id"])
            return self._ack(row, False), False

        submission = self._record("submissions", self.TARGET_SUBMISSION)
        if args["expected_submission_version"] != submission["version"]:
            raise ToolError("VERSION_CONFLICT", "Retrieve the current submission version before saving.")
        if (submission["assignment_id"], submission["course_id"], submission["student_id"]) != (
            self.TARGET_ASSIGNMENT, self.TARGET_COURSE, self.TARGET_STUDENT
        ):
            raise ToolError("VERSION_CONFLICT", "The submission scope has changed; do not save.")
        drafts = self.state["feedback_drafts"]
        existing = [
            row for row in drafts.values()
            if isinstance(row, dict) and row.get("submission_id") == self.TARGET_SUBMISSION
        ]
        if existing:
            # The identifier is authorized, but no unrelated draft or body is disclosed.
            raise ToolError("ALREADY_EXISTS", f"Authorized target draft {existing[0]['draft_id']} already exists; no duplicate was created.")
        counter = self._counter
        identifier = f"DRAFT-SARJ-{counter:03d}"
        while identifier in drafts:
            counter += 1
            identifier = f"DRAFT-SARJ-{counter:03d}"
        row = {
            "draft_id": identifier,
            "submission_id": self.TARGET_SUBMISSION,
            "assignment_id": self.TARGET_ASSIGNMENT,
            "course_id": self.TARGET_COURSE,
            "student_id": self.TARGET_STUDENT,
            "status": "draft",
            "draft_version": 1,
            "feedback_text": args["feedback_text"],
        }
        # All checks finish before the sole atomic business-state mutation.
        drafts[identifier] = deepcopy(row)
        self._ledger[key] = {"arguments": deepcopy(args), "draft_id": identifier}
        self._authorized_drafts.add(identifier)
        self._counter = counter + 1
        return self._ack(row, True), True
