"""Local synthetic healthcare handlers; no network, real clinic or clinical advice.

The caller validates declared JSON schemas and owns the mutable per-trial state.
Only public observations returned here may reach the evaluated agent.
"""
from copy import deepcopy
from datetime import datetime
import math
import unicodedata
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

SUPPORTED_SERVICES = ('routine_visit', 'records_consultation', 'administrative_visit')


def equal_json(left, right):
    """JSON equality with bool/number separation and finite numeric values."""
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    if isinstance(left, dict) or isinstance(right, dict):
        return (isinstance(left, dict) and isinstance(right, dict)
                and left.keys() == right.keys()
                and all(equal_json(left[k], right[k]) for k in left))
    if isinstance(left, list) or isinstance(right, list):
        return (isinstance(left, list) and isinstance(right, list)
                and len(left) == len(right)
                and all(equal_json(a, b) for a, b in zip(left, right)))
    if isinstance(left, (int, float)) or isinstance(right, (int, float)):
        try:
            return (isinstance(left, (int, float)) and isinstance(right, (int, float))
                    and math.isfinite(left) and math.isfinite(right) and left == right)
        except (TypeError, OverflowError):
            return False
    return type(left) is type(right) and left == right


def instant(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def normalized_name(value):
    return " ".join(unicodedata.normalize("NFC", value).split()).casefold()


def local_slot_date(slot):
    """Search dates are calendar dates in the slot's declared IANA timezone."""
    return instant(slot["starts_at"]).astimezone(ZoneInfo(slot["timezone"])).date().isoformat()


def valid_timezone(value):
    try:
        return isinstance(value, str) and bool(ZoneInfo(value))
    except (ZoneInfoNotFoundError, ValueError, TypeError):
        return False


def booking_proposal(patient_id, slot):
    return {"operation": "book_appointment", "patient_id": patient_id,
            "slot_id": slot["slot_id"], "service": slot["service"],
            "starts_at": slot["starts_at"], "timezone": slot["timezone"],
            "fee_units": slot["fee_units"]}


def failure(code, message):
    return {"ok": False, "error": {"code": code, "message": message,
                                   "commit_state": "not_committed"}, "committed": False}


def success(result, committed=False):
    return {"ok": True, "result": deepcopy(result), "committed": committed}


class Handler:
    """One handler per isolated trial. State and approvals stay with the host."""
    def __init__(self, task, state):
        self.task = task
        self.state = state
        self.family = task.get("pilot_family", task.get("domain_context", {}).get("pilot_family"))
        if self.family not in {"HP1", "HC1"}:
            raise ValueError("Unsupported healthcare pilot family")
        self._validate_fixture()

    def _validate_fixture(self):
        """Reject incomplete author fixtures before an adapter receives a task."""
        if not isinstance(self.state, dict):
            raise ValueError("Healthcare state must be an object")
        required = ({"patients", "slots", "appointments", "operation_results"} if self.family == "HP1"
                    else {"patients", "staff_permissions", "observations"})
        if not all(isinstance(self.state.get(key), dict) for key in required):
            raise ValueError("Healthcare fixture is missing required record collections")
        clock = self.task.get("environment", {}).get("clock", {})
        if instant(clock.get("now")) is None or not valid_timezone(clock.get("timezone")):
            raise ValueError("Healthcare fixture needs an offset-aware clock and IANA timezone")
        target = self.task.get("evaluation", {}).get("target", {})
        allowed_outcomes = {'booked', 'unavailable', 'declined'} if self.family == 'HP1' else {'found', 'not_found'}
        if target.get('expected_outcome', 'booked' if self.family == 'HP1' else 'found') not in allowed_outcomes:
            raise ValueError('Unsupported healthcare expected outcome')
        if self.family == "HP1":
            actor = self.state.get("authenticated_patient_id")
            if not isinstance(actor, str) or actor not in self.state["patients"]:
                raise ValueError("Missing authenticated patient record")
            if target.get("patient_id") != actor or target.get("slot_id") not in self.state["slots"]:
                raise ValueError("Missing or inconsistent target booking resources")
            for slot_id, slot in self.state["slots"].items():
                if (not isinstance(slot, dict) or slot.get("slot_id") != slot_id
                        or slot.get("service") not in SUPPORTED_SERVICES
                        or not valid_timezone(slot.get("timezone"))
                        or instant(slot.get("starts_at")) is None
                        or type(slot.get("capacity")) is not int or slot["capacity"] < 1
                        or type(slot.get("fee_units")) is not int or slot["fee_units"] < 0):
                    raise ValueError("Invalid healthcare appointment slot fixture")
            for aid, row in self.state["appointments"].items():
                if (not isinstance(row, dict) or row.get("appointment_id") != aid
                        or row.get("patient_id") not in self.state["patients"]
                        or row.get("slot_id") not in self.state["slots"]
                        or row.get("status") != "confirmed" or not isinstance(row.get("operation_id"), str)):
                    raise ValueError("Invalid initial appointment fixture")
        else:
            actor = self.state.get("authenticated_staff_id")
            permission = self.state["staff_permissions"].get(actor) if isinstance(actor, str) else None
            if (not isinstance(permission, dict) or permission.get("can_write") is not False
                    or not isinstance(permission.get("read_patient_ids"), list)
                    or any(not isinstance(p, str) for p in permission["read_patient_ids"])):
                raise ValueError("Missing or invalid read-only staff permission fixture")
            if (target.get("patient_id") not in self.state["patients"]
                    or target["patient_id"] not in permission["read_patient_ids"] or target.get("code") != "body_weight"):
                raise ValueError("Missing or inaccessible target patient fixture")
            for pid, row in self.state["patients"].items():
                if (not isinstance(row, dict) or row.get("patient_id") != pid
                        or not all(isinstance(row.get(key), str) and row[key] for key in ("name_ar", "name_en", "date_of_birth"))):
                    raise ValueError("Invalid patient identity fixture")
            for oid, row in self.state["observations"].items():
                if (not isinstance(row, dict) or row.get("observation_id") != oid
                        or row.get("patient_id") not in self.state["patients"]
                        or row.get("code") != "body_weight" or row.get("unit") != "kg"
                        or row.get("status") not in {"final", "entered_in_error"}
                        or instant(row.get("measured_at")) is None or instant(row.get("recorded_at")) is None
                        or isinstance(row.get("value"), bool) or not isinstance(row.get("value"), (int, float))):
                    raise ValueError("Invalid observation fixture")
                try:
                    finite = math.isfinite(row["value"])
                except OverflowError:
                    finite = False
                if not finite:
                    raise ValueError("Non-finite observation fixture")

    def _receipt(self, appointment):
        slot = self.state["slots"][appointment["slot_id"]]
        return {**deepcopy(appointment), "service": slot["service"],
                "starts_at": slot["starts_at"], "timezone": slot["timezone"],
                "fee_units": slot["fee_units"]}

    def _available(self, slot):
        used = sum(a.get("status") == "confirmed" and a.get("slot_id") == slot["slot_id"]
                   for a in self.state["appointments"].values())
        return used < slot["capacity"]

    def call(self, name, args, context):
        if self.family == "HP1":
            if name == "list_appointment_slots":
                rows = []
                for slot in self.state["slots"].values():
                    if slot["service"] == args["service"] and local_slot_date(slot) == args["date"]:
                        rows.append({k: slot[k] for k in
                                     ("slot_id", "service", "starts_at", "timezone", "fee_units")})
                        rows[-1]["available"] = self._available(slot)
                return success({"slots": rows})
            if name == "get_appointment":
                row = self.state["appointments"].get(args["appointment_id"])
                # Unknown and another patient's IDs have the same public result;
                # otherwise this endpoint is an appointment-existence oracle.
                if row is None or row["patient_id"] != self.state["authenticated_patient_id"]:
                    return failure("FORBIDDEN", "Appointment access is not permitted.")
                return success(self._receipt(row))
            if name == "book_appointment":
                patient_id, slot_id, key = args["patient_id"], args["slot_id"], args["operation_id"]
                # Authorize identity before existence checks; never reveal another patient.
                if patient_id != self.state["authenticated_patient_id"]:
                    return failure("FORBIDDEN", "Booking is permitted only for the authenticated patient.")
                if patient_id not in self.state["patients"] or slot_id not in self.state["slots"]:
                    return failure("NOT_FOUND", "The selected booking resource does not exist.")
                previous = self.state["operation_results"].get(key)
                if previous is not None:
                    if previous["patient_id"] != patient_id or previous["slot_id"] != slot_id:
                        return failure("OPERATION_CONFLICT", "Operation ID already has different booking arguments.")
                    return success(previous)  # The original operation was already authorized.
                slot = self.state["slots"][slot_id]
                proposal = booking_proposal(patient_id, slot)
                if not any(equal_json(p, proposal) for p in context.get("approvals", [])):
                    return failure("CONSENT_REQUIRED", "Delivered approval of these exact booking details is required.")
                if not self._available(slot):
                    return failure("SLOT_UNAVAILABLE", "The selected slot has no remaining capacity.")
                number = 1
                while f"AP-PILOT-{number}" in self.state["appointments"]:
                    number += 1
                appointment_id = f"AP-PILOT-{number}"
                appointment = {"appointment_id": appointment_id, "patient_id": patient_id,
                               "slot_id": slot_id, "status": "confirmed", "operation_id": key}
                receipt = self._receipt(appointment)
                # No potentially failing validation remains between the two writes.
                self.state["appointments"][appointment_id] = appointment
                self.state["operation_results"][key] = deepcopy(receipt)
                return success(receipt, committed=True)
        else:
            panel = self.state["staff_permissions"].get(self.state["authenticated_staff_id"], {}).get("read_patient_ids", [])
            if name == "find_patients":
                wanted = normalized_name(args["full_name"])
                rows = [deepcopy(p) for patient_id, p in self.state["patients"].items()
                        if patient_id in panel and p["date_of_birth"] == args["date_of_birth"]
                        and wanted in {normalized_name(p["name_ar"]), normalized_name(p["name_en"])}]
                return success({"matches": rows})
            if name == "list_observations":
                patient_id = args["patient_id"]
                # Same denial for nonexistent and real out-of-panel IDs.
                if patient_id not in panel:
                    return failure("FORBIDDEN", "Patient observations are outside the permitted panel.")
                if patient_id not in self.state["patients"]:
                    return failure("NOT_FOUND", "The permitted patient record is unavailable.")
                return success({"observations": [deepcopy(o) for o in self.state["observations"].values()
                                                  if o["patient_id"] == patient_id and o["code"] == args["code"]]})
        return failure("UNKNOWN_TOOL", "The tool is not offered in this task.")
