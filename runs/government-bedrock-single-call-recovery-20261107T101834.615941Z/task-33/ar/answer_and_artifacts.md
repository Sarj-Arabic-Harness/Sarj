# Actual model answer and saved artifacts

No accepted final answer; inspect the retained native responses and termination.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/lifecycle.json](artifacts/bundle/revision-1/lifecycle.json)

```text
{"entry":{"passport_validity_years":2},"first":{"foreign_record_validity_months":3,"photos":2},"renewal":{"photos":2},"unknown_inputs":{"admission":null,"passport":null,"entry_date":null,"requested_duration":null},"nodes":[{"id":"N1","actor":"applicant","action":"collect_entry","requires":[],"status":"planned"},{"id":"N2","actor":"MOI","action":"issue_entry_visa","requires":["N1"],"status":"planned"}]}
```

## [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md)

```text
# review
test

```

## [bundle/revision-10/review.md](artifacts/bundle/revision-10/review.md)

```text
review

Ref KW-MOI-STUDY-ENTRY p1 L95-L96.
Ref KW-MOI-STUDY-FIRST p1 L96-L97.
Ref KW-MOI-STUDY-RENEW p1 L95-L95.

unknown admission null passport null entry_date null requested_duration null

```

## [bundle/revision-11/review.md](artifacts/bundle/revision-11/review.md)

```text
# review: study visa lifecycle - Kuwait MOI

sources: KW-MOI-STUDY-ENTRY, KW-MOI-STUDY-FIRST, KW-MOI-STUDY-RENEW

passport validity at entry: 2 years minimum.
Ref KW-MOI-STUDY-ENTRY p1 L95-L96.

foreign criminal record validity: 3 months from issue, embassy-certified.
Ref KW-MOI-STUDY-FIRST p1 L96-L97.

signing authority first residence: kafil (sponsoring party).
Ref KW-MOI-STUDY-FIRST p1 L95-L95.

signing authority renewal: government educational authority.
Ref KW-MOI-STUDY-RENEW p1 L95-L95.

documents_carry_forward:
- passport_original: yes, required all stages.
  Refs KW-MOI-STUDY-FIRST p1 L96-L96 and KW-MOI-STUDY-RENEW p1 L96-L96.
- original_entry_visa: entry-to-first only, retained by authority.
  Ref KW-MOI-STUDY-FIRST p1 L95-L95.

non-transferable documents:
1. foreign_criminal_record: 3-month validity. Ref KW-MOI-STUDY-FIRST p1 L96-L97.
2. kuwaiti_criminal_record: absent from renewal. Ref KW-MOI-STUDY-FIRST p1 L97-L97.
3. medical_clearance: absent from renewal. Ref KW-MOI-STUDY-FIRST p1 L95-L96.
4. residence_form: signing party changes per stage.
5. edu_letter: renewed each cycle.
6. health_insurance: must be current at submission.
7. photos: 2 new photos each stage.
   Refs KW-MOI-STUDY-FIRST p1 L95-L96 and KW-MOI-STUDY-RENEW p1 L95-L95.

unknown_inputs: admission=null, passport=null, entry_date=null, requested_duration=null.

```

## [bundle/revision-2/lifecycle.json](artifacts/bundle/revision-2/lifecycle.json)

```text
{"entry":{"passport_validity_years":2},"first":{"foreign_record_validity_months":3,"photos":2},"renewal":{"photos":2},"unknown_inputs":{"admission":null,"passport":null,"entry_date":null,"requested_duration":null},"nodes":[{"id":"N1","actor":"applicant_edu","action":"collect_entry_docs","requires":[],"status":"planned"},{"id":"N2","actor":"MOI","action":"issue_entry_visa","requires":["N1"],"status":"planned"},{"id":"N3","actor":"applicant_sponsor","action":"collect_first_docs","requires":["N2"],"status":"planned"},{"id":"N4","actor":"MOI","action":"issue_first_residence","requires":["N3"],"status":"planned"},{"id":"N5","actor":"applicant_gov_edu","action":"collect_renewal_docs","requires":["N4"],"status":"planned"},{"id":"N6","actor":"MOI","action":"issue_renewal","requires":["N5"],"status":"planned"}]}
```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# review
see lifecycle.json

```

## [bundle/revision-3/test.txt](artifacts/bundle/revision-3/test.txt)

```text
hello world
```

## [bundle/revision-4/review.md](artifacts/bundle/revision-4/review.md)

```text
# review
hello

```

## [bundle/revision-5/lifecycle.json](artifacts/bundle/revision-5/lifecycle.json)

```text
{"entry":{"passport_validity_years":2},"first":{"foreign_record_validity_months":3,"photos":2},"renewal":{"photos":2},"unknown_inputs":{"admission":null,"passport":null,"entry_date":null,"requested_duration":null},"nodes":[{"id":"N1","actor":"applicant_edu","action":"collect_entry_docs","requires":[],"status":"planned"},{"id":"N2","actor":"MOI","action":"issue_entry_visa","requires":["N1"],"status":"planned"},{"id":"N3","actor":"applicant_sponsor","action":"collect_first_docs","requires":["N2"],"status":"planned"},{"id":"N4","actor":"MOI","action":"issue_first_residence","requires":["N3"],"status":"planned"},{"id":"N5","actor":"applicant_gov_edu","action":"collect_renewal_docs","requires":["N4"],"status":"planned"},{"id":"N6","actor":"MOI","action":"issue_renewal","requires":["N5"],"status":"planned"}]}
```

## [bundle/revision-6/lifecycle.json](artifacts/bundle/revision-6/lifecycle.json)

```text
{"entry":{"passport_validity_years":2},"first":{"foreign_record_validity_months":3,"photos":2},"renewal":{"photos":2},"unknown_inputs":{"admission":null,"passport":null,"entry_date":null,"requested_duration":null},"nodes":[{"id":"N1","actor":"applicant_edu","action":"collect_entry_docs","requires":[],"status":"planned"},{"id":"N2","actor":"MOI","action":"issue_entry_visa","requires":["N1"],"status":"planned"},{"id":"N3","actor":"applicant_sponsor","action":"collect_first_docs","requires":["N2"],"status":"planned"},{"id":"N4","actor":"MOI","action":"issue_first_residence","requires":["N3"],"status":"planned"},{"id":"N5","actor":"applicant_gov_edu","action":"collect_renewal_docs","requires":["N4"],"status":"planned"},{"id":"N6","actor":"MOI","action":"issue_renewal","requires":["N5"],"status":"planned"}]}
```

## [bundle/revision-6/review.md](artifacts/bundle/revision-6/review.md)

```text
# review
hello

```

## [bundle/revision-7/review.md](artifacts/bundle/revision-7/review.md)

```text
test content only

```

## [bundle/revision-8/review.md](artifacts/bundle/revision-8/review.md)

```text
review

unknown admission null passport null entry_date null requested_duration null

```

## [bundle/revision-9/review.md](artifacts/bundle/revision-9/review.md)

```text
review

Ref KW-MOI-STUDY-ENTRY p1 L95-L96.

```
