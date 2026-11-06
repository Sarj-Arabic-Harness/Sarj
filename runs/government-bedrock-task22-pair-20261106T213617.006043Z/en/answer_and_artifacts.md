# Actual model answer and saved artifacts

No accepted final answer; inspect the retained native responses and termination.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md)

```text
# Transfer Readiness Guide Art17 to Art18

Source: KW-MOI-TRANSFER-17-18 and KW-MOI-RESIDENCE-FORM

## Requirements [KW-MOI-TRANSFER-17-18#p1:L95-L97]

1. Residence transfer request form (restype=18, Dropdown1=transfer)
2. Official government letter with end-of-service date
3. Two 6x4 blue-background photos
4. Original passport plus copy
5. Work permit (MOSA or computer printout)
6. Criminal record certificate (validity unknown - U1)
7. Health insurance certificate (issuer unknown - U2)
8. Dependants passports and civil IDs
9. Resident original civil ID
10. Valid signature attestation plus copy (issuer unknown - U3)
11. Delegate ID copy (proxy only)

## Form Sections [KW-MOI-RESIDENCE-FORM]

Section A Resident data (filled by applicant):
- Arabic name [p1:L153-L154]
- Full Name [p1:L155-L156]
- CID [p1:L143-L144]
- DOB [p1:L145-L146]
- Sex [p1:L149-L150]
- Birthplace [p1:L151-L152]
- Passport No [p1:L157-L158]
- Passport type [p1:L159-L160]
- Issue date [p1:L161-L162]
- Expiry date [p1:L163-L164]
- Occupation [p1:L165-L166]
- Relation [p1:L167-L189]
- Nationality [p1:L192-L219]
- restype: choose 18 private work [p1:L131-L133]
- Procedure type: choose transfer of sponsorship [p1:L136-L138]

Section B New private employer data:
- CID-2 [p1:L220-L221]
- Company name [p1:L224-L225]
- Employer nationality [p1:L230-L258]
- Employer occupation [p1:L259-L260]
- Salary [p1:L261-L262]
- Email [p1:L226-L227]
- Governorate [p1:L263-L265]
- Area [p1:L266-L277]
- Block/Street/Building [p1:L278-L283]
- Tel [p1:L284-L285]

Section C Transferring party (old government entity): filled by gov representative with CID signature and stamp [p1:L37-L47]

Section D Employer declaration: new private employer signs undertaking on responsibility, repatriation, criminal and health compliance [p1:L50-L92]

Section E Dependants page 2: up to 10 dependants name DOB relation sex [p2:L1-L28]

Section F Official use only: filled by residency officer - visa number audit notes archive stamp [p2:L13-L17]

## Unknowns requiring verification before submission

U1 Criminal record validity [KW-MOI-TRANSFER-17-18#p1:L96]
U2 Health insurance issuer and validity [KW-MOI-TRANSFER-17-18#p1:L96]
U3 Signature attestation authority [KW-MOI-TRANSFER-17-18#p1:L97]
U4 Duration of new Art18 residence [KW-MOI-TRANSFER-17-18#p1:L93-L98]
U5 Physical presence of government entity rep required or not [KW-MOI-TRANSFER-17-18#p1:L95]
U6 Last update date of requirements unknown [KW-MOI-TRANSFER-17-18#p1:L1-L130]
U7 Transfer fees not stated - check visa fees page [KW-MOI-TRANSFER-17-18#p1:L65]

## Contact
General Directorate of Residency Affairs [KW-MOI-TRANSFER-17-18#p1:L121-L126]
Phone 25582960 / 25582961
WhatsApp +96597288200 / +96597288211

```

## [bundle/revision-1/residence.pdf](artifacts/bundle/revision-1/residence.pdf)

Original binary artifact; use the link above.

## [bundle/revision-1/transfer.json](artifacts/bundle/revision-1/transfer.json)

```text
{"from_article":"Art17-Gov","to_article":"Art18-Private","requirements":[{"seq":1,"item":"Residence transfer request form","source_ref":"KW-MOI-TRANSFER-17-18#p1:L95"},{"seq":2,"item":"Official letter from government entity approving transfer with end-of-service date","source_ref":"KW-MOI-TRANSFER-17-18#p1:L95"},{"seq":3,"item":"2 passport photos blue background 6x4","source_ref":"KW-MOI-TRANSFER-17-18#p1:L95"},{"seq":4,"item":"Original passport plus copy","source_ref":"KW-MOI-TRANSFER-17-18#p1:L95-L96"},{"seq":5,"item":"Work permit from MOSA or printed from computer system","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96"},{"seq":6,"item":"Criminal record certificate","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96"},{"seq":7,"item":"Health insurance certificate","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96"},{"seq":8,"item":"Passports and civil IDs of dependants under sponsorship","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96-L97"},{"seq":9,"item":"Original civil ID of resident","source_ref":"KW-MOI-TRANSFER-17-18#p1:L97"},{"seq":10,"item":"Valid signature attestation plus copy","source_ref":"KW-MOI-TRANSFER-17-18#p1:L97"},{"seq":11,"item":"Copy of delegate ID (if submitted by proxy)","source_ref":"KW-MOI-TRANSFER-17-18#p1:L97"}],"applicant_fields":{"resident_name":null,"civil_id":null,"passport_number":null,"sponsor":null,"employment_end_date":null,"requested_duration":null},"unknowns":[{"id":"U1","description":"Validity period of criminal record certificate not specified in source","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96"},{"id":"U2","description":"Issuing authority and validity of health insurance certificate not specified","source_ref":"KW-MOI-TRANSFER-17-18#p1:L96"},{"id":"U3","description":"Authority for signature attestation not specified","source_ref":"KW-MOI-TRANSFER-17-18#p1:L97"},{"id":"U4","description":"Duration of Art18 residence granted after transfer not mentioned","source_ref":"KW-MOI-TRANSFER-17-18#p1:L93-L98"},{"id":"U5","description":"Whether physical presence of government entity representative is required","source_ref":"KW-MOI-TRANSFER-17-18#p1:L95"},{"id":"U6","description":"Publication date or last update of requirements page unknown","source_ref":"KW-MOI-TRANSFER-17-18#p1:L1-L130"},{"id":"U7","description":"Transfer fees not stated on procedure page","source_ref":"KW-MOI-TRANSFER-17-18#p1:L65"}]}
```
