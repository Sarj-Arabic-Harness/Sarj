# review: Establishment Card Issuance - ICP

Source: AE-ICP-ESTABLISHMENT
URL: https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d
Captured: 2026-11-07T10:48:44 UTC
Warning: No publication or effective date in source. Independent human review of text extraction is pending.

---

## 1. Amounts Not Suitable for a Single General Invoice

### 1.1 Tourism Financial Guarantee - 75,000 AED
Reason: This is a refundable financial guarantee (kafalah/deposit), NOT a service fee.
It is lodged as security and is recoverable upon termination. Bundling it into a service
fee invoice mixes recoverable and non-recoverable amounts and misleads the applicant.
Ref: [AE-ICP-ESTABLISHMENT#p1:L133-L133]

### 1.2 System Subscription Guarantee - 1,000 AED
Reason: A refundable deposit held as security for system access; returned on termination.
Must not appear on the same line as service fees.
Ref: [AE-ICP-ESTABLISHMENT#p1:L134-L134]

### 1.3 Guarantee Deposit Administrative Fee - 20 AED
Reason: An administrative charge linked only to the act of lodging the financial guarantee,
not to the issuance service itself. Needs a separate line item tied to the guarantee process
so its nature is transparent to the applicant.
Ref: [AE-ICP-ESTABLISHMENT#p1:L135-L135]

### 1.4 Electronic System Subscription - 2,000 AED
Reason: This is a recurring annual subscription fee, not a one-time issuance fee.
It must be shown separately from the per-year issuance fee (100 AED) to make its
recurring nature visible. Conflating the two hides the true ongoing cost.
Government ref: [AE-ICP-ESTABLISHMENT#p1:L129-L129]
Private ref:    [AE-ICP-ESTABLISHMENT#p1:L136-L136]

Practical summary: A standard issuance invoice should contain only:
  application fee (100) + issuance fee per year x N years + smart services fee (100).
Guarantees and the subscription must appear as separate clearly-labelled items
with a recoverable / non-recoverable tag on each.

---

## 2. Free-Zone Company Path and Conditions

### 2.1 Filing Channel
Free-zone companies do NOT file directly via the ICP smart portal or mobile app.
They must file THROUGH the Free Zone Authority they belong to.
Ref: [AE-ICP-ESTABLISHMENT#p1:L117-L117]

### 2.2 Applicable Fees (same as Private Sector tab)
- Application fee:          100 AED  [AE-ICP-ESTABLISHMENT#p1:L130-L130]
- Annual issuance fee:      100 AED  [AE-ICP-ESTABLISHMENT#p1:L131-L131]
- Smart services fee:       100 AED  [AE-ICP-ESTABLISHMENT#p1:L132-L132]
- System subscription:    2,000 AED  [AE-ICP-ESTABLISHMENT#p1:L136-L136]
- System guarantee:        1,000 AED  [AE-ICP-ESTABLISHMENT#p1:L134-L134]
- Guarantee deposit fee:      20 AED  [AE-ICP-ESTABLISHMENT#p1:L135-L135]
- Tourism guarantee (if applicable): 75,000 AED  [AE-ICP-ESTABLISHMENT#p1:L133-L133]

### 2.3 Required Documents (same as Private Sector)
Ref: [AE-ICP-ESTABLISHMENT#p1:L142-L146]
- Trade license (LLC: include names of relevant owners)
- Signature authorization letter
- Articles of association (for partnerships)
- Any local government requirements per emirate

---

## 3. Authorized Signatories - Conditions

### 3.1 Core Condition (all categories)
A valid ID card OR unified number (for visitors without an ID yet) of at least one
authorized signatory is mandatory. No procedure can begin without it.
Ref: [AE-ICP-ESTABLISHMENT#p1:L114-L114]

### 3.2 Government Entities
- An official letter requesting file opening, signed by the board chairperson
  or their delegate. [AE-ICP-ESTABLISHMENT#p1:L140-L140]
- A signature authorization letter listing the authorized signatories.
  [AE-ICP-ESTABLISHMENT#p1:L141-L141]
- Establishment decree confirming the body exists by law.
  [AE-ICP-ESTABLISHMENT#p1:L123-L123]

### 3.3 Private Sector and Free-Zone Companies
- Signature authorization letter. [AE-ICP-ESTABLISHMENT#p1:L144-L144]
- Articles of association for partnerships. [AE-ICP-ESTABLISHMENT#p1:L145-L145]
- The source does not further specify a required signatory rank for private entities;
  only the authorization letter is mandated.

---

## 4. Unknown Inputs (unknown_inputs)

| Field                      | Reason |
|----------------------------|--------|
| applicant_category         | Not provided; determines entire fee structure and document set |
| years                      | Number of issuance years unknown; issuance fee = 100 x years |
| tourism_status             | Whether establishment is a tourism entity; triggers 75,000 AED guarantee |
| local_emirate_requirements | Vary per emirate; not specified in the federal document [AE-ICP-ESTABLISHMENT#p1:L146-L146] |
| payable_total              | Cannot be computed without category, years, and tourism status |

---

## 5. Penalties

| Violation                                          | Amount (AED) | Ref |
|----------------------------------------------------|-------------|-----|
| Non-compliance with ICP instructions or breaching establishment commitments | 2,000 | [AE-ICP-ESTABLISHMENT#p1:L118-L118] |
| Obtaining entry visas for an inactive establishment | 20,000 | [AE-ICP-ESTABLISHMENT#p1:L119-L119] |
| Misuse of smart services                           | 2,000 | [AE-ICP-ESTABLISHMENT#p1:L120-L120] |

---

## 6. Evidence Limits

- No effective or publication date for the fee schedule is given in the source.
- The source does not explicitly clarify whether free-zone companies face separate
  guarantee rules from mainland private companies within the shared tab.
- No table in the source distinguishes free-zone fees from private-sector fees.
- Human review of document text extraction is pending per source metadata.
