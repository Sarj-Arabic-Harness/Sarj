# UAE Residence Permit Category Comparison - Auditable Review

Source document: AE-ICP-RESIDENCE
URL: https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64
Captured UTC: 2026-11-06T14:00:05 | human_review_pending: true

---

## 1. Comparative summary

| Item | Family (expat sponsor) | Retiree | Property owner |
|---|---|---|---|
| Passport validity | 6 months min | 6 months min | 6 months min |
| Age or service | none for sponsor | 15 yr service OR age 55 | none |
| Financial threshold | 3000/mo+housing OR 4000/mo no-housing | property/deposit 1M AED OR annual 240K AED | monthly 10K AED OR solvency proof |
| Property | none | optional alternative | mandatory: complete+registered+owned+habitable |
| Bank statement | not mentioned | 6 months income-route | not specified |
| Completion deadline | 60d from entry | 60d from entry | 60d from entry |
| Late penalty | 50 AED/day | 50 AED/day | 50 AED/day |
| Duration granted | equals sponsor | NOT STATED in text | NOT STATED in text |

---

## 2. Key differences

### 2.1 Monthly income equivalent

Family with housing: 3000 AED - lowest. [AE-ICP-RESIDENCE#p1:139]
Family without housing: 4000 AED - gap from absent employer housing. [AE-ICP-RESIDENCE#p1:139]
Property owner: 10000 AED/month - 2.5x family-no-housing floor. [AE-ICP-RESIDENCE#p1:131]
Retiree income route: 20000 AED/month derived from 240000/12. [AE-ICP-RESIDENCE#p1:123] Highest, 2x property owner.

### 2.2 Nested OR logic in retiree

OR-1 qualification: service >= 15 yr OR age >= 55. [AE-ICP-RESIDENCE#p1:121]
OR-2 finances: property/deposit >= 1M OR annual >= 240K. [AE-ICP-RESIDENCE#p1:122-123]

### 2.3 Son age limit in family category

Sons: below 25 only (exclusive upper bound). Daughters: unmarried any age. Special-needs: any age. [AE-ICP-RESIDENCE#p1:136-137]

### 2.4 Property: access condition vs financial alternative

Property owner: property IS the access condition; no minimum value stated in source. [AE-ICP-RESIDENCE#p1:128-130]
Retiree: property at >= 1M AED is one of three financial alternatives only. [AE-ICP-RESIDENCE#p1:122]

### 2.5 Dual deadlines in retiree - two different start points

Residence completion: 60 days from ENTRY DATE. [AE-ICP-RESIDENCE#p1:125]
Deposit placement: 60 days from RESIDENCE ISSUE DATE. [AE-ICP-RESIDENCE#p1:122]
These are sequential: deposit window opens only after residence is issued.

---

## 3. Limits on fee and eligibility calculation

### 3.1 Fees cannot be totalled for any individual

Fees in source [AE-ICP-RESIDENCE#p1:173-178]:
- Application fee: 100 AED
- Permit per year: 100 AED
- Smart services: 100 AED

Total impossible because:
(a) Residence duration for retiree and property owner not stated in source.
(b) No personal profile present and no application requested.
(c) Source does not assign different base fees to the three target categories.

### 3.2 Residence duration not stated for retiree and property owner

Source states duration explicitly only for UAE/GCC-citizen sponsor family (2 yr or 5 yr). [AE-ICP-RESIDENCE#p1:149-150]

### 3.3 Solvency alternative in property owner is undefined

Allows solvency proof with no numeric floor or document type. [AE-ICP-RESIDENCE#p1:131]

### 3.4 Incomplete document list for property owner

Source checklist: passport, photo, utility bill only. [AE-ICP-RESIDENCE#p1:211-213] Registration evidence required by P2-P4 is absent from the formal checklist.

### 3.5 Foreign currency equivalents - exchange rate undefined

Both retiree [AE-ICP-RESIDENCE#p1:123] and property owner [AE-ICP-RESIDENCE#p1:131] accept foreign equiv; reference rate and proof mechanism not defined in source.

---

## 4. Deadlines - start point per category

| Category | Deadline | Start point | Source |
|---|---|---|---|
| Family | 60d to complete | entry date | AE-ICP-RESIDENCE#p1:143 |
| Retiree - residence | 60d | entry date | AE-ICP-RESIDENCE#p1:125 |
| Retiree - deposit | 60d | RESIDENCE ISSUE DATE | AE-ICP-RESIDENCE#p1:122 |
| Property owner | 60d to complete | entry date | AE-ICP-RESIDENCE#p1:133 |

---

## 5. AND/OR logic map

Family:
  F1 AND F2(spouse|son<25|unmarried-daughter|special-needs|green-1st-degree)
  AND F3 AND (F4a:3000+housing OR F4b:4000+no-housing)
  AND F5 AND F6 AND F7

Retiree:
  R1 AND (R2a:service>=15yr OR R2b:age>=55)
  AND (R3a:property>=1M OR R3b:deposit>=1M-within-60d-issue OR R3c:annual>=240K+bank6m)

Property owner:
  P1 AND P2 AND P3 AND P4
  AND (P5a:monthly>=10K OR P5b:solvency-undefined)

---

Not legal advice. No residence application is being filed.
