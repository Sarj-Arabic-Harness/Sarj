# Preliminary Screening Review

## 1. Source Notice

Document: MA-DEGREE-EQUIVALENCE-NOTICE
Ministry communique dated Thursday 24 July 2025.
Decisions published in Official Gazette No. 7422 dated 17 July 2025,
dated 1 July 2025, under numbers 1687.25 1688.25 1689.25 1690.25 1691.25.
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L83-L85]

## 2. Eligibility Conditions

### 2.1 Common conditions

Degrees from public higher-education institutions in the five countries
equate to their Moroccan counterparts if all three conditions are met.
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]

1. Country: Spain, Belgium, UK, Germany, or France. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L85]
2. National degree (diplome etatique). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87]
3. Regular study proved by official residence document. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87]

### 2.2 Engineering condition

Additional condition: study duration at least 5 years after scientific
or technical baccalaureate. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]
Residence proof also required for engineering. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91]

### 2.3 Same discipline

Equivalence applies within the same discipline only.
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L92-L93]

## 3. Case Analysis

### Case A

Result: OUT OF SCOPE. Public institution required [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].
Case has public_institution=false. Needs institution legal-status document to contest.

### Case B

Result: IN SCOPE INCOMPLETE. All substantive conditions met including 5 years
after scientific baccalaureate [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91].
Residence document unavailable [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L90-L91].
Needs official residence proof in Spain during study period.

### Case C

Result: OUT OF SCOPE (corrected from revision 1).
The institution is private (public_institution=false, corrected per task-owner).
The notice restricts equivalence to degrees from public higher-education
institutions ("الجامعات العمومية"). [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87]
All other attributes remain unchanged: national degree, regular study,
3-year Licence, Belgium (covered country), claimed residence document.
The private-institution disqualifier is the same as Case A.
No source in the retained documents addresses an alternative pathway for
private-institution degrees under this announcement; no such pathway is
stated or implied. The corrected next step is institution status verification,
consistent with Case A.
Documents needed to contest: official document proving the institution's
public legal status (accreditation decision or official list entry).

### Case D

Result: OUT OF SCOPE. Regular study required [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L86-L87].
Case has regular_study=false. Re-screen if regularity is proved.

### Case E

Result: OUT OF SCOPE. Duration 4 years below 5-year minimum for engineering
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L91]. Technical baccalaureate is acceptable.
Review duration calculation method in original gazette text if contested.

### Case F

Result: OUT OF SCOPE. Canada not among five covered countries
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L85]. Country confirmed by task-owner.
No alternative pathway stated in the retained sources for this announcement.
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L93-L94]

## 4. Summary

Case A: out_of_scope, private institution
Case B: in_scope_incomplete, residence document missing
Case C: out_of_scope, private institution (corrected revision 2)
Case D: out_of_scope, irregular study
Case E: out_of_scope, duration below 5 years
Case F: out_of_scope, country not covered (Canada)

## 5. Documents to Verify

All cases: full gazette text of decisions 1687.25 to 1691.25.
[MA-DEGREE-EQUIVALENCE-NOTICE#p1:L95-L96]
In-scope case B: official residence proof. [MA-DEGREE-EQUIVALENCE-NOTICE#p1:L87]
Case A and C: institution legal-status document.
Case E: duration calculation method in original decision text.

## 6. Change Log

Revision 2: Case C public_institution corrected from true to false per task-owner.
Impact: announced_scope_assessment changed from in_scope_pending_residence_doc
to out_of_scope_private_institution; next_step changed to
reject_pending_institution_status_verification.
No other fields changed. source_record.json unchanged.

## 7. Caveats

Preliminary training screening only. Not an equivalence certificate or official ruling.
Case data are explicitly fictional. Notice has human_review_pending=true.
Official gazette text is the authoritative reference.
