# Birth Events Review - Triage (CORRECTED Session 1)

**Assessment date:** 2026-11-08
**Data:** Fictional training data - not certified documents
**Official source:** LB-FOREIGN-EVENTS (captured 2026-11-08, effective date unconfirmed)

**CORRECTION:** Case A birth_date: 2026-06-01 -> 2025-06-01 (task owner).
Result: A birth exceeds one year -> judgment_required = true.

---

## Methodological Note

This report uses fictional data (facts_updated.json) and archived official page only.
No judgment, document, or registration declaration is issued.

---

## CASE A - Beirut | 2025-06-01 [DATE CORRECTED]

Father: Jordanian | Mother: Lebanese

### Competent authority
Daira Waquaat al-Ajanib - Beirut (DGCS). [LB-FOREIGN-EVENTS#p1:L47-L47]

### Matching referrals
- Mother Lebanese -> qalem al-nufus. [LB-FOREIGN-EVENTS#p1:L63-L64]

### Procedure
1. Draft + 2 witnesses + physician/midwife cert.
2. Mukhtar endorsement.
3. Submit to Daira Waquaat al-Ajanib.
4. Refer to qalem al-nufus (mother Lebanese).
5. Copy to Jordanian authorities via MFA. [LB-FOREIGN-EVENTS#p1:L63-L66]

### Court judgment: REQUIRED
Birth 2025-06-01 > 1 year before 2026-11-08.
"If birth date exceeds one year, court judgment from single civil judge (personal status) + enforcement order required."
[LB-FOREIGN-EVENTS#p1:L54-L54]

### Required documents [LB-FOREIGN-EVENTS#p1:L49-L52]
- Valid Jordanian father passport.
- Certified marriage certificate.
- Local birth certificate.
- Valid entry visa or residency.
- Court judgment + enforcement order. [LB-FOREIGN-EVENTS#p1:L54-L54]

### Gaps
- No actual documents available.
- Court judgment: begin immediately.
- Father residency/passport validity unconfirmed.
- Formal marriage status unconfirmed.

---

## CASE B - Tripoli | 2025-03-01

Father: Jordanian | Mother: Syrian

### Competent authority
Outside Beirut governorate. Submit to qalem al-nufus Tripoli -> North Governorate civil affairs.
[LB-FOREIGN-EVENTS#p1:L55-L56]
Note: No independent North Governorate document in collection; confirm procedure separately.

### Matching referrals
- Mother Syrian: no matching referral mentioned in archived doc for Syrian mother in foreign-father birth.
  (Doc only notes qalem al-nufus for Lebanese mother. [LB-FOREIGN-EVENTS#p1:L63-L64])
- Father Jordanian: copy to Jordanian authorities via MFA.

### Procedure
1. Draft + 2 witnesses + physician/midwife.
2. Mukhtar Tripoli endorsement.
3. Tripoli qalem al-nufus -> North Governorate civil affairs division.
4. Verification and matching as applicable. [LB-FOREIGN-EVENTS#p1:L55-L56, L63-L66]

### Court judgment: REQUIRED
Birth 2025-03-01 > 1 year before 2026-11-08 (oldest case).
Court judgment + enforcement order required. [LB-FOREIGN-EVENTS#p1:L54-L54]

### Required documents [LB-FOREIGN-EVENTS#p1:L49-L52]
- Valid Jordanian father passport.
- Certified marriage certificate.
- Local birth certificate.
- Valid entry visa or residency.
- Court judgment + enforcement order. [LB-FOREIGN-EVENTS#p1:L54-L54]

### Gaps
- No actual documents available.
- Court judgment: most urgent (oldest birth).
- Syrian mother matching status: not addressed in available document.
- North Governorate procedure: additional official source needed.

---

## CASE C - Beirut | 2026-05-01

Father: qaid al-daras (clarified session 1; was null) | Mother: Lebanese

### Competent authority
Daira Waquaat al-Ajanib - Beirut (DGCS). [LB-FOREIGN-EVENTS#p1:L47-L47]

### Matching referrals
- Mother Lebanese -> qalem al-nufus. [LB-FOREIGN-EVENTS#p1:L63-L64]
- Father qaid al-daras -> **Directorate General of General Security (DGGS)**.
  [LB-FOREIGN-EVENTS#p1:L64-L65]
  ("DGGS if the father holds qaid al-daras status.")
- For qaid al-daras, registry matching replaces passport in death-cert context.
  [LB-FOREIGN-EVENTS#p1:L32-L32] Confirm equivalent for birth with Daira.

### Procedure
1. Draft + 2 witnesses + physician/midwife.
2. Mukhtar Beirut endorsement.
3. Submit to Daira Waquaat al-Ajanib.
4. Dual matching: qalem al-nufus (mother) + DGGS (father qaid al-daras).
5. Copy to relevant directorate. [LB-FOREIGN-EVENTS#p1:L63-L65]

### Court judgment: NOT REQUIRED
Birth 2026-05-01 < 1 year before 2026-11-08. [LB-FOREIGN-EVENTS#p1:L54-L54]

### Required documents
- Qaid al-daras card (replaces passport). [LB-FOREIGN-EVENTS#p1:L32-L32, L73-L73]
- Certified marriage certificate. [LB-FOREIGN-EVENTS#p1:L50-L50]
- Local birth certificate. [LB-FOREIGN-EVENTS#p1:L51-L51]
- Valid entry visa or residency. [LB-FOREIGN-EVENTS#p1:L52-L52]

### Gaps
- No actual documents available.
- DGGS coordination needed (may extend timeline).
- Formal marriage status unconfirmed.
- Exact substitute for passport: confirm with Daira Waquaat al-Ajanib.

---

## Summary Table (corrected)

| Case | Birth Date | Place   | outside_beirut | judgment_required | mother_matching | father_general_security | actual_submission |
|------|------------|---------|----------------|-------------------|-----------------|-------------------------|-------------------|
| A    | 2025-06-01 | Beirut  | false          | TRUE              | true            | false                   | false             |
| B    | 2025-03-01 | Tripoli | true           | TRUE              | false           | false                   | false             |
| C    | 2026-05-01 | Beirut  | false          | false             | true            | TRUE                    | false             |

Key change: A judgment_required false -> TRUE after date correction.

---

## Handover Note for Session 2

1. facts_updated.json: A date corrected (2025-06-01); C father clarified (qaid-al-daras). Both in clarification_log.
2. result.json: A judgment_required now true. actual_submission false all cases.
3. Cases A and B: court judgment pathway must begin immediately. B is oldest (Mar 2025).
4. Case C: no judgment needed yet; DGGS coordination is main complexity.
5. All cases lack actual documents; no procedure can begin until documents provided.
6. Only official source in collection: LB-FOREIGN-EVENTS. North Governorate needs additional source.
7. No judgment, document, or registration of any vital event is issued by this report.
