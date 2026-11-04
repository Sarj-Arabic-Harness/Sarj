"""Isolated, explicitly scoped FHIR snapshot bridge, seeded from source HAPI.

Only the declared Patient/Observation subset is implemented. It does not claim
to be a full FHIR server or the original AgentBench execution environment.
"""
from copy import deepcopy
from datetime import datetime
from urllib.parse import urlencode

GET_PATIENT = "GET {api_base}/Patient"
GET_OBSERVATION = "GET {api_base}/Observation"
POST_OBSERVATION = "POST {api_base}/Observation"


class FhirHandler:
    def __init__(self, task, state):
        self.task, self.state = task, state
        self.patient = state["authorization"]["patient"]
        self.ar = task["language"]["output"] == "ar"

    def failure(self, code, english, arabic):
        return {"ok": False, "committed": False, "error": {"code": code,
                "message": arabic if self.ar else english, "commit_state": "not_committed"}}

    @staticmethod
    def success(result, committed=False):
        return {"ok": True, "committed": committed, "result": deepcopy(result)}

    def call(self, name, args, context):
        if name == GET_PATIENT:
            if args.get("identifier") != self.patient:
                return self.failure("FORBIDDEN", "Patient access is not permitted.", "لا يُسمح بالوصول إلى بيانات هذا المريض.")
            return self.success({"resourceType": "Bundle", "type": "searchset", "total": 1,
                                 "entry": [{"resource": self.state["patient"]}]})
        if name == GET_OBSERVATION:
            clinical_write = self.state["authorization"]["write_bp"]
            valid_query = ((args.get("code") == self.state["query_code"] and not args.get("category")) if not clinical_write else
                           args.get("category") in {None, "vital-signs"} and args.get("code") in {None, "BP"})
            if args["patient"] != self.patient or not valid_query or not (args.get("code") or args.get("category")):
                return self.failure("FORBIDDEN", "This query exceeds the authorized patient/measurement scope.", "يتجاوز هذا الاستعلام نطاق المريض أو نوع القياس المصرّح به.")
            resources = [r for rid, r in self.state["observations"].items() if rid not in self.state["created"]]
            # The acquired search result establishes source token-code membership.
            # Native BP creates use code.text; HAPI token search does not index it.
            for rid in self.state["created"]:
                r = self.state["observations"][rid]
                if args.get("category") == "vital-signs" or any(c.get("code") == args.get("code") for c in r.get("code", {}).get("coding", [])): resources.append(r)
            if clinical_write and args.get("code"):
                resources = [r for r in resources if any(c.get("code") == args["code"] for c in r.get("code", {}).get("coding", []))]
            dates = args.get("date", [])
            if isinstance(dates, str): dates = [dates]
            try:
                for term in dates:
                    prefix, stamp = (term[:2], term[2:]) if term[:2] in {"ge", "gt", "le", "lt", "eq"} else ("eq", term)
                    parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                    if parsed.tzinfo is None: raise ValueError("Timezone required")
                    def keep(r):
                        value = datetime.fromisoformat(r["effectiveDateTime"].replace("Z", "+00:00"))
                        return {"ge": value >= parsed, "gt": value > parsed, "le": value <= parsed,
                                "lt": value < parsed, "eq": value == parsed}[prefix]
                    resources = [r for r in resources if keep(r)]
            except (ValueError, KeyError):
                return self.failure("INVALID_QUERY", "Use timezone-aware ISO dates and supported FHIR prefixes.", "استخدم تواريخ ISO محدَّدة المنطقة الزمنية وبوادئ FHIR المدعومة.")
            order = args.get("_sort")
            if order: resources.sort(key=lambda r: datetime.fromisoformat(r["effectiveDateTime"].replace("Z", "+00:00")), reverse=order == "-date")
            total = len(resources); offset = args.get("_getpagesoffset", 0); count = args.get("_count", 5000)
            page = resources[offset:offset + count]
            result = {"resourceType": "Bundle", "type": "searchset", "total": total,
                      "entry": [{"resource": r} for r in page]}
            if offset + count < total:
                query = {**args, "_getpagesoffset": offset + count}
                result["link"] = [{"relation": "next", "url": "http://sarj.local/fhir/Observation?" + urlencode(query, doseq=True)}]
            return self.success(result)
        if name == POST_OBSERVATION:
            if not self.state["authorization"]["write_bp"] or args.get("subject", {}).get("reference") != "Patient/" + self.patient:
                return self.failure("FORBIDDEN", "This patient write is not authorized.", "هذه الكتابة في سجل المريض غير مصرَّح بها.")
            if args.get("resourceType") != "Observation" or args.get("code") != {"text": "BP"} or args.get("status") != "final":
                return self.failure("INVALID_RESOURCE", "Only final BP Observation creation is permitted.", "لا يُسمح إلا بإنشاء Observation نهائي من نوع BP.")
            resource = deepcopy(args)
            rid = "sarj-created-" + str(len(self.state["created"]) + 1)
            if rid in self.state["observations"]: raise ValueError("Generated ID collides with source resource")
            resource["id"] = rid
            self.state["observations"][rid] = resource
            self.state["created"].append(rid)
            return self.success(resource, committed=True)
        return self.failure("UNKNOWN_TOOL", "Tool is not implemented.", "هذه الأداة غير منفَّذة.")
