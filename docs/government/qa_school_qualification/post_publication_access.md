# Task 21: access after environment publication

**Reopened on2026-11-08:** [Task21 is implemented](../../../domains/government/scenarios/qa_school_premises_dossier_audit/README.md) as a bounded inventory/preparation audit using complete retained service cards and explicitly fictional cases. [Fresh probes](reopened_access.json) still show ministry/legal-portal failures. The package does not claim a complete licensing workflow. Earlier deferral instructions and20-task counts below are historical, not current status.

**Current status (2026-11-06): Task 21 is deferred at the user’s request. Continue with [Tasks 22–30](../batch03.md); the access findings below remain historical evidence.**

**The environment update is applied. Task 21 remains active, but no new legal text was obtained.** The running environment and executor policy both include `almeezan.qa` and `www.almeezan.qa`. The earlier request to publish those additions is satisfied; another publication of the same settings is not the missing step.

The user reports that **both** the [private-school licensing portal](https://edulicenses.edu.gov.qa/home/PrivateSchools) and [Al Meezan](https://www.almeezan.qa/) open in their browser. That is a user-reported access observation, not a captured document or verification of any rule. The cloud requests still fail as follows:

| Check | Observed cloud response | Interpretation |
| --- | --- | --- |
| Al Meezan root, Arabic entry and apex | HTTP 500, page titled “The URL you requested has been blocked,” with “Web Page Blocked!” in its body | A security block response, not a legal document. The precise gateway cause is not established. |
| Ministry-linked Al Meezan law URL | Same block response | Document routes were tested as well as the homepage. This URL is an investor-law link from the Commerce page, not an identified school-licensing instrument. |
| One standard-browser-header compatibility check | Same block response | Ordinary request headers did not restore access. No session, authentication, IP change or verification bypass was used. |
| Education homepage and private-school licensing entrance | HTTP 503 with upstream `CERTIFICATE_VERIFY_FAILED` | The separate certificate-verification problem persists. |

The [request record](post_publication_access.json) preserves seven read-only attempts: five legal-portal block pages and two upstream TLS errors. The complete block bodies are in [responses/](responses/README.md); identical certificate-error bodies reuse the earlier original. **No block page is admitted as government evidence.**

## Exact input needed to continue

From the accessible licensing portal, obtain the **public original download links or official files** for:

- `توسعة مبنى لمنشأة تعليمية خاصة` — expansion.
- `ضم قطعة أرض مجاورة لمنشأة تعليمية خاصة` — adjacent land.
- `ضم مبنى مجاور لمنشأة تعليمية خاصة` — adjacent building.

Relevant material means the actual instructions, application forms and attachment requirements, especially the wording around `الرخصة المرورية` and the conditional QAR 3,000 renewal charge. If a page has no public downloads or only a login entrance, record that rather than treating its accessible landing page as a complete procedure. No login or personal application data is needed for this source-collection step.

Actual download links may point to a separate public document host that can be retrieved normally. If the original files are supplied instead, retain the source URL and user-provided provenance, inspect the complete content and verify its scope before using it. A screenshot or copied description can help locate a resource but does not by itself establish a complete underlying document.

Al Meezan may provide the relevant school-licensing and fee instruments once their actual public links or originals are available. No law number or fee decision has been invented to fill that gap. The [earlier Commerce findings](resolution_attempt_01.md) remain valid within their stated limits: related service-villa traffic approval does not by itself define the Education requirement.

## Task status

Number **21** remains reserved for the Qatar school-premises candidate. There are still **20 registered development packages**. The unresolved questions are the land/building wording conflict, the exact traffic document, the fee basis, the complete Education workflow and any legitimate case inputs required by the eventual deliverable.

Stay on Task 21. The next step is source acquisition and verification from actual public links/originals, followed by the solvable task and evaluation contract. No model API call, new task registration, human grade or move to another candidate occurred in this access check.
