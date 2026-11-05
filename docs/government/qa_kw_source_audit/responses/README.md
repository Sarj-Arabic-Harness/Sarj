# Diagnostic responses

These retained error, rejection, redirect and login bodies are **not government procedure evidence**. HTTP 200 can still mean a rejected request or a login page. No authenticated workflow was accessed. See the [audit](../audit.json) for status, timestamp and hash and the [research report](../README.md) for interpretation.

| Capture ID | Country | Observed content | Requested origin |
| --- | --- | --- | --- |
| [qa_interior](qa_interior.txt) | QA | http error after redirect | [Official URL](https://portal.moi.gov.qa/) |
| [kw_portal](kw_portal.html) | KW | gateway error | [Official URL](https://e.gov.kw/) |
| [qa_gov](qa_gov.txt) | QA | http error | [Official URL](https://www.gov.qa/) |
| [kw_passports](kw_passports.html) | KW | redirect response without procedure | [Official URL](https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1) |
| [kw_residence_eform](kw_residence_eform.html) | KW | login page not application | [Official URL](https://eservices6.moi.gov.kw/MOIeforms.nsf/ResidencyApp?OpenForm&LangId=1) |
| [qa_interior_forms](qa_interior_forms.html) | QA | request rejected with http 200 | [Official URL](https://portal.moi.gov.qa/wps/portal/MOIInternet/deptformsindex) |
| [kw_municipality](kw_municipality.html) | KW | request rejected with http 200 | [Official URL](https://www.baladia.gov.kw/) |
| [kw_paci](kw_paci.txt) | KW | http error | [Official URL](https://www.paci.gov.kw/) |
