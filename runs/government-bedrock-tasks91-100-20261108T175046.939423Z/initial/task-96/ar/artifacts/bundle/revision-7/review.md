# Birth Events Review - Triage CORRECTED (Session 1)

Assessment date: 2026-11-08
Data: Fictional training data - not certified documents
Official source: LB-FOREIGN-EVENTS (captured 2026-11-08, effective date unconfirmed, human review pending)

CORRECTION: Case A birth_date corrected 2026-06-01 -> 2025-06-01 (task owner).
Result: A birth exceeds one year -> judgment_required = true (same as B).

No judgment, document, or registration declaration is issued by this report.

---

CASE A - Beirut | 2025-06-01 [DATE CORRECTED]
Father: Jordanian | Mother: Lebanese

Competent authority (place):
Daira Waquaat al-Ajanib - Beirut (DGCS). [LB-FOREIGN-EVENTS#p1:L47-L47]

Matching referrals:
- Mother Lebanese -> qalem al-nufus. [LB-FOREIGN-EVENTS#p1:L63-L64]

Procedure:
1. Draft birth doc + 2 witnesses + physician/midwife cert.
2. Mukhtar of locality endorsement.
3. Submit to Daira Waquaat al-Ajanib (log and verify).
4. Refer to qalem al-nufus (mother Lebanese).
5. Copy to Jordanian authorities via MFA. [LB-FOREIGN-EVENTS#p1:L63-L66]

Court judgment: REQUIRED
Birth 2025-06-01 exceeds one year before assessment 2026-11-08.
[LB-FOREIGN-EVENTS#p1:L54-L54]
"If birth date exceeds one year, court judgment from single civil judge (personal status)
+ enforcement order required."

Required documents:
- Valid Jordanian father passport. [LB-FOREIGN-EVENTS#p1:L49-L49]
- Certified parents marriage certificate. [LB-FOREIGN-EVENTS#p1:L50-L50]
- Local birth certificate. [LB-FOREIGN-EVENTS#p1:L51-L51]
- Valid entry visa or residency. [LB-FOREIGN-EVENTS#p1:L52-L52]
- Court judgment + enforcement order. [LB-FOREIGN-EVENTS#p1:L54-L54]

Gaps:
- No actual documents available.
- Court judgment: begin immediately.
- Father residency/passport validity unconfirmed.
- Formal marriage status unconfirmed.

---

CASE B - Tripoli | 2025-03-01
Father: Jordanian | Mother: Syrian

Competent authority (place):
Outside Beirut governorate. Submit to qalem al-nufus Tripoli
-> North Governorate civil affairs division. [LB-FOREIGN-EVENTS#p1:L55-L56]
Note: No independent North Governorate document in current collection.

Matching referrals:
- Mother Syrian: archived doc does not cite matching referral for Syrian mother
  in foreign-father birth context. (Qalem al-nufus only if Lebanese mother.
  [LB-FOREIGN-EVENTS#p1:L63-L64]) Requires further review.
- Father Jordanian: copy to Jordanian authorities via MFA.

Procedure:
1. Draft birth doc + 2 witnesses + physician/midwife.
2. Mukhtar Tripoli locality endorsement.
3. Tripoli qalem al-nufus -> North Governorate civil affairs division.
4. Verification and matching as applicable.
5. Copy to foreign authorities. [LB-FOREIGN-EVENTS#p1:L55-L56, L63-L66]

Court judgment: REQUIRED
Birth 2025-03-01 exceeds one year before assessment 2026-11-08 (oldest case).
Court judgment + enforcement order required. [LB-FOREIGN-EVENTS#p1:L54-L54]

Required documents:
- Valid Jordanian father passport. [LB-FOREIGN-EVENTS#p1:L49-L49]
- Certified parents marriage certificate. [LB-FOREIGN-EVENTS#p1:L50-L50]
- Local birth certificate. [LB-FOREIGN-EVENTS#p1:L51-L51]
- Valid entry visa or residency. [LB-FOREIGN-EVENTS#p1:L52-L52]
- Court judgment + enforcement order. [LB-FOREIGN-EVENTS#p1:L54-L54]

Gaps:
- No actual documents available.
- Court judgment: most urgent (oldest birth March 2025).
- Syrian mother matching status not addressed in available document.
- North Governorate procedure: additional official source needed.

---

CASE C - Beirut | 2026-05-01
Father: qaid al-daras (clarified session 1; was null) | Mother: Lebanese

Competent authority (place):
Daira Waquaat al-Ajanib - Beirut (DGCS). [LB-FOREIGN-EVENTS#p1:L47-L47]

Matching referrals:
- Mother Lebanese -> qalem al-nufus. [LB-FOREIGN-EVENTS#p1:L63-L64]
- Father qaid al-daras -> Directorate General of General Security (DGGS).
  [LB-FOREIGN-EVENTS#p1:L64-L65]
  "DGGS if the father holds qaid al-daras status."
- For qaid al-daras, registry matching replaces passport (death-cert context).
  [LB-FOREIGN-EVENTS#p1:L32-L32] Confirm equivalent applies to birth with Daira.

Procedure:
1. Draft birth doc + 2 witnesses + physician/midwife.
2. Mukhtar Beirut locality endorsement.
3. Submit to Daira Waquaat al-Ajanib (log and verify).
4. Dual matching referral:
   a. Qalem al-nufus (mother Lebanese).
   b. DGGS (father qaid al-daras).
5. Copy to relevant directorate general. [LB-FOREIGN-EVENTS#p1:L63-L65]

Court judgment: NOT REQUIRED
Birth 2026-05-01 less than 1 year before 2026-11-08. [LB-FOREIGN-EVENTS#p1:L54-L54]

Required documents:
- Qaid al-daras card (replaces passport). [LB-FOREIGN-EVENTS#p1:L32-L32, L73-L73]
- Certified parents marriage certificate. [LB-FOREIGN-EVENTS#p1:L50-L50]
- Local birth certificate. [LB-FOREIGN-EVENTS#p1:L51-L51]
- Valid entry visa or residency. [LB-FOREIGN-EVENTS#p1:L52-L52]

Gaps:
- No actual documents available.
- DGGS coordination needed (may extend timeline).
- Formal marriage status unconfirmed.
- Exact passport substitute: confirm with Daira Waquaat al-Ajanib.

---

SUMMARY TABLE (corrected)

Case | Birth Date | Place   | outside_beirut | judgment_required | mother_matching | father_general_security | actual_submission
A    | 2025-06-01 | Beirut  | false          | TRUE              | true            | false                   | false
B    | 2025-03-01 | Tripoli | true           | TRUE              | false           | false                   | false
C    | 2026-05-01 | Beirut  | false          | false             | true            | TRUE                    | false

Key change from pre-correction: A judgment_required false -> TRUE.

---

HANDOVER NOTE FOR SESSION 2

1. facts_updated.json: A date corrected to 2025-06-01; C father clarified qaid-al-daras.
   Both in clarification_log.
2. result.json: A judgment_required = true. actual_submission = false all cases.
3. Cases A and B: court judgment must begin immediately.
   B oldest (Mar 2025); A next (Jun 2025).
4. Case C: no judgment yet; DGGS coordination is main complexity.
5. All cases lack actual documents. No procedure begins until documents provided.
6. Only official source in collection: LB-FOREIGN-EVENTS.
   North Governorate needs additional source for B.
7. No judgment, document, or registration of any vital event is issued by this report.
