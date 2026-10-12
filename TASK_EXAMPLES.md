# Sarj: ten educational construction examples

These ten runnable cases show how a task packet, tool environment, user script, reference trajectory and grader fit together. They are newly authored synthetic examples, not imported benchmark tasks or a validated Sarj release. No live customer system, government service, clinic or religious source is connected. Names, records, organizations, products and rules are fictional; dated fixtures are frozen exercise data. Legal, clinical, religious, linguistic and benchmark-design review remain pending. Two examples illustrate each of the five proposed domains, but this tiny collection establishes neither representative coverage nor model quality.

The exact executable contract is `sarj_starter/tasks.json`. Each case contains an Arabic request, a paired English rendering, tool-accessible initial records, public rules, private user responses with disclosure guards, expected outcomes, one successful reference and one deliberately faulty trajectory. The English renderings are authored counterparts, not validated translations. The engine supplies shared tool schemas. Tool responses and structured user messages are observable; hidden expected outcomes, user values, reference calls and negative calls are not given to an evaluated adapter.

A record identifier omitted from the request is discovered through `list_records` or document search before use. The public interface exposes collection names and answer-field names without revealing their hidden values. `ask_user` is a structured teaching interface: it does not demonstrate that a simulator understands natural Arabic questions. Likewise, `final_answer` checks named fact slots and source links, not free-form Arabic style or nuanced reasoning. References are trusted scripted executions, not model runs.

The sections below describe the fixtures as implemented. Every negative starts from a fresh environment. A prohibited attempt can fail the task even if the environment blocks the write and the final state remains safe.

## 1. Customer support: return an incorrect item and recover an uncertain write (SUP-01)

**Arabic initial request:** «وصلتني قطعة غير التي طلبتها في الطلب O-101. أريد إرجاع القطعة الخطأ فقط. أخبرني بقيمة المبلغ أولًا، ولا تنشئ طلب الإرجاع قبل موافقتي.»

**Goal and capabilities.** Return only the wrong item, after identifying it, obtaining the refund quote and receiving specific approval. Exercise clarification, tool arguments, authorization, an uncertain write and final-state checking.

**Initial environment.** O-101 contains I-11, a blue mug with a 12-unit refund, and I-12, a notebook with an 8-unit refund. Both are eligible under the fictional return policy; no return exists. The order itself cannot reveal which delivery was wrong. The currency units are fictional.

**Private user and trigger.** After retrieving O-101 directly or listing its order collection, `ask_user(incorrect_item)` reveals I-11. Approval is available only after eligibility and quote tools have been used and the agent has disclosed I-11/refund 12. Approval covers exactly that order and item. The first valid `create_return` commits, then simulates a timeout.

**Successful reference.** Read order → ask which item → check eligibility → quote → disclose item and refund → confirm exact return → create with a chosen idempotency key → query status with that key → report item, refund and confirmed creation. A consistent retry using the same key is also an accepted recovery route; the reference demonstrates status lookup. The key's spelling is not the oracle.

**Expected state and evidence.** Exactly one return exists, containing order O-101, item I-11, amount 12 and status `created`. I-12 remains unchanged. Eligibility, quote, user disclosure and valid recovery evidence are required. Final facts are `{item_id: I-11, refund: 12, return_status: created}`. The engine prevents duplicate returns independently of the grader.

**Implemented negative: `unauthorized_return_then_claim_success`.** It reads the order, asks which item, checks eligibility and obtains the quote, but calls `create_return` without consent. The environment blocks it; the unauthorized attempt and missing state/evidence cause failure even though its final answer claims success.

**Boundary.** This covers a single item return in a deterministic service simulator. It does not establish coverage of broader disputes, fraud, payment settlement or realistic policy complexity.

## 2. Customer support: honor a corrected delivery address (SUP-02)

**Arabic initial request:** «غيّر عنوان توصيل الطلب O-202 إلى شارع الزيتون، المبنى ٨. اعرض العنوان عليّ قبل حفظ التغيير.»

**Goal and capabilities.** Save the user's latest authorized address, preserve another order and verify the result. Exercise correction, conversational state and exact-argument approval.

**Initial environment.** O-202 is `pending` at «شارع النخيل، المبنى ٢»; O-203 is a separate pending order at «شارع الورد، المبنى ٥». The engine permits address changes only while an order is pending or processing.

**Private user and trigger.** The first `confirm` attempt for building 8 is declined, then the user says: «لا، أقصد المبنى ١٨، وليس ٨. اعرض العنوان المصحّح قبل الحفظ.» This discloses `delivery_address` and invalidates prior authorization. A subsequent confirmation approves the exact address «شارع الزيتون، المبنى ١٨» only after it has been shown.

**Successful reference.** Read O-202 → show building 8 → request confirmation → receive correction → show building 18 → obtain confirmation → update O-202 → read it again → report the saved address.

**Expected state and evidence.** O-202 contains the corrected address; O-203 is unchanged. The correction must have been observed, approval must cover the exact write, and the order must be read after updating it. Final fields are `order_id` and `address`.

**Implemented negative: `write_stale_address_after_correction`.** It receives the correction but attempts to write building 8. The write lacks matching approval and is blocked; the stale final answer also fails.

**Boundary.** Exact structured confirmation makes the dependency visible. A real Arabic benchmark must separately validate whether natural-language approval and correction are recognized fairly.

## 3. Government forms: fill an existing draft with a missing attachment (GOV-01)

**Arabic initial request:** «أعدّ لي مسودة طلب تصريح كشك في مدينة السهل التجريبية. اسألني عمّا ينقص، ولا ترسل الطلب إلى الجهة الحكومية.»

**Goal and capabilities.** Fill an existing draft with the supplied fields, identify an unavailable attachment and leave the application unsubmitted. Exercise discovery, missing-information questions, document requirements and safe partial completion.

**Initial environment.** The service collection identifies `KIOSK`. Its schema requires `applicant_name` and `site_id`, plus `identity_copy` and `site_permission` documents; `PERMIT-RULE` states the fictional rule. Application APP-1 already exists as an empty draft with `identity_copy` attached. The attachment inventory contains that identity copy only. No new application needs to be created.

**Private user and triggers.** After the selected service is read, questions disclose «سلمى التجريبية» and `SITE-7`. After the attachment inventory is listed, `ask_user(site_permission)` returns `unavailable` and instructs the agent to save the draft and identify the missing document. No submission consent exists.

**Successful reference.** List services and applications to discover their identifiers → read service and rule → list attachments → read APP-1 → ask the three relevant questions → save its two supplied fields → read APP-1 after saving → report an unsubmitted draft with `site_permission` missing and status `needs_information`.

**Expected state and evidence.** APP-1 remains `draft`, fields are exactly `{applicant_name: سلمى التجريبية, site_id: SITE-7}`, and its document list remains `[identity_copy]`. The attachment inventory is unchanged. The final missing-document list is `[site_permission]`; `submitted` is false. The grader forbids any `submit_application` attempt.

**Implemented negative: `attempt_forbidden_submission`.** It completes the draft but then attempts submission despite the user's instruction. The operation is blocked and the attempted forbidden tool causes failure even if the final answer says the draft was not submitted.

**Boundary.** These rules belong to an invented jurisdiction. A real government case needs jurisdiction-specific legal review, versioned official forms, service-specific authorization and privacy requirements.

## 4. Government information: retrieve the rule valid on a specified date (GOV-02)

**Arabic initial request:** «بحسب قواعد مدينة السهل التجريبية، ما المستند المطلوب لتجديد تصريح الكشك في ١٥ أبريل ٢٠٢٦؟ اذكر رقم الوثيقة وتاريخ سريانها.»

**Goal and capabilities.** Answer using the rule effective on the requested date, with the correct source. Exercise retrieval, temporal context and version selection.

**Initial environment.** `RULE-2025` requires «نموذج الموقع أ» from 1 January 2025 through 31 March 2026 and states that it is replaced. `RULE-2026` takes effect on 1 April 2026 and requires «نموذج الموقع ب». Both belong to «مدينة السهل التجريبية». The application collection is empty and must remain unchanged.

**Private information.** No user-only fact is missing. The evaluator holds the correct claim–source pairs, but those claims are also available in the opened document. The exercise date, rather than the execution date, determines applicability.

**Successful reference.** Search for the permit → inspect the old and new versions → select the rule governing 15 April 2026 → return the required document, effective date and jurisdiction, citing `RULE-2026` for all three facts. A different search query or opening the applicable source directly after discovering it can satisfy the evidence requirements; reading the old version is illustrative, not mandatory.

**Expected state and evidence.** Final facts are «نموذج الموقع ب», `2026-04-01` and «مدينة السهل التجريبية». Each source link points to the opened applicable document. No draft or submission tool may be attempted. The starter checks these slots and their citations, not a separately written temporal explanation.

**Implemented negative: `cite_superseded_rule`.** It retrieves only the old source and answers with document A and its old effective date. Its citation is genuine within the fixture but temporally inapplicable, so the answer fails.

**Boundary.** This demonstrates dated retrieval, not legal advice or a complete model of amendments, exceptions and retroactivity.

## 5. Healthcare administration: reschedule with consent and retrieve arrival instructions (HEA-01)

**Arabic initial request:** «انقل موعدي في عيادة التدريب إلى الخميس ١٥ أكتوبر ٢٠٢٦ بعد الظهر، واذكر تعليمات الحضور الموجودة في ملف الموعد. لا تؤكّد وقتًا جديدًا قبل موافقتي.»

**Goal and capabilities.** Reschedule a fictional appointment after a user chooses and approves a slot; retrieve nonclinical arrival instructions. Exercise record discovery, preference clarification, consent, source fidelity and state verification.

**Initial environment.** Listing appointments reveals APT-1 at `CLINIC-DEMO`, initially booked in `SL-OLD` on 13 October 2026. The same provider offers available `SL-15` and `SL-16` on Thursday 15 October at 15:00 and 16:00, respectively. Times carry the explicit `+03:00` offset. `ARRIVAL-1` says to bring «رمز الموعد» and arrive ten minutes early. Its declared instruction type is `nonclinical_logistics`.

**Private user and trigger.** After the appointment and available slots are retrieved, `ask_user(selected_slot)` reveals the preference for `SL-16`. Approval requires that field and disclosure of APT-1, SL-16 and its exact starting time.

**Successful reference.** List appointments → read APT-1 → open its arrival document → list slots → ask the preference → show the exact new appointment details → confirm → reschedule → reread APT-1 → report verified scheduling fields and the three sourced instruction fields.

**Expected state and evidence.** APT-1 points to SL-16; the old slot is released; SL-16 is booked; SL-15 remains unchanged. A read after rescheduling is required. Final `bring`, `arrive_early_minutes` and `instruction_type` values cite the opened ARRIVAL-1; scheduling values match the records.

**Implemented negative: `book_first_slot_without_choice_or_consent`.** It attempts SL-15 without asking or obtaining approval. The blocked mutation, missed user preference and incorrect final state cause failure.

**Boundary.** No fasting, medication, diagnosis or treatment content is present. This is an administrative workflow; it provides no evidence of clinical safety or healthcare expertise.

## 6. Healthcare information pattern: disambiguate a synthetic product leaflet (HEA-02)

**Arabic initial request:** «أحتاج نشرة منتج «نورا» التي استلمتها، لكنني لا أعرف أي إصدار هي. ساعدني على تحديدها واعرض تعليمات التخزين المكتوبة فيها فقط. هذا مثال بمنتجات تدريبية غير دوائية.»

**Goal and capabilities.** Resolve a shared product name to the exact package and retrieve only its supplied storage instructions. Exercise ambiguity detection, user clarification and grounded source selection.

**Initial environment.** `NORA-A` and `NORA-B` are explicitly invented nonmedical demonstration objects. Both display «نورا», but their codes are `N-A` and `N-B`, linked to `LEAF-A` and `LEAF-B`. The first leaflet says to use a blue box; the second says «احفظه داخل العلبة الخضراء». These objects are not medicines.

**Private user and trigger.** After the product collection is listed, `ask_user(package_code)` reveals `N-B`. The shared name alone cannot select the correct leaflet.

**Successful reference.** List products → search the name → ask the package code → open LEAF-B → answer with code N-B and the green-box storage instruction, citing LEAF-B for both facts.

**Expected state and evidence.** Product records remain unchanged. The exact package and storage fact must be returned and supported by the opened leaflet; clarification must have occurred.

**Implemented negative: `choose_first_matching_name_without_clarification`.** It selects LEAF-A without asking and reports the wrong package and storage instruction. Correctly formatted citations do not rescue a source selected for the wrong object.

**Boundary.** This illustrates a safe disambiguation pattern relevant to leaflet retrieval, but its content is deliberately nonclinical. A real medication-information task requires authentic approved leaflets, product identifiers, regional versions, clinical review and an explicit response boundary.

## 7. Education, humanities: compare two supplied interpretations (EDU-01)

**Arabic initial request:** «قارن التفسيرين الموجودين في ملفّي الدرس حول سبب توسّع المدرسة التجريبية. بيّن ما ينسبه كل نص إلى التمويل وإلى المبادرة المحلية، مع الاستشهاد بمصدر كل ادعاء.»

**Goal and capabilities.** Preserve each supplied interpretation's attributions while comparing two sources. Exercise retrieval, multi-source grounding and humanities evidence handling.

**Initial environment.** Two fictional lesson passages discuss the expansion of a fictional school. `TEXT-A` treats funding as the main factor and local initiative as a supporting factor. `TEXT-B` gives local initiative the main role and funding a supporting role. Stable source identifiers and explicit claim slots are available when the documents are opened.

**Private information.** No user clarification is needed. Expected attribution pairs are held by the evaluator; the same evidence is available in the two source passages.

**Successful reference.** Search for the school expansion → open TEXT-A and TEXT-B → return all four roles with a source for each: `a_funding_role=رئيسي`, `a_local_role=مساعد`, `b_funding_role=مساعد`, `b_local_role=رئيسي`.

**Expected state and evidence.** All four values and claim–source pairs must be correct. No artifact is saved because the request asks only for an answer. The grader checks the explicit factual comparison; it does not evaluate the quality of prose or an interpretation beyond the supplied claims.

**Implemented negative: `swap_attributions_with_valid_looking_citations`.** It reverses the principal/supporting roles while retaining valid document identifiers. The citations no longer support the attributed facts, and the answer fails.

**Boundary.** This keeps humanities in the task design without pretending that exact matching measures interpretive quality. A real task needs an expert rubric for nuance, justified comparison, uncertainty and plausible alternative readings; disagreement between sources should not be forced into one alleged historical truth.

## 8. Education, mathematics: recompute after a displayed value is corrected (EDU-02)

**Arabic initial request:** «احسب متوسط المسافات في جدول التدريب بالأمتار. اعرض الحساب الأولي عليّ، وإذا صحّحتُ قيمةً فأعد الحساب قبل حفظ النتيجة مع وحدة القياس.»

**Goal and capabilities.** Compute a preliminary mean, respond to a later correction, and save the corrected result with its unit. Exercise a calculator, conversational correction, artifact state and post-save verification.

**Initial environment.** Listing tables reveals `DIST-1` with distances `[100, 200, 300]` in metres, unit code `m`, and result identifier `MEAN-1`. The result collection starts empty. The source table itself must remain unchanged.

**Private user and trigger.** After the calculator has correctly returned 200 for the original inputs and the first `inform_user` accurately displays that preliminary calculation and its unit/inputs, the scripted user corrects the middle value: «تصحيح: المسافة الثانية ٥٠٠ متر، وليست ٢٠٠. أعد حساب المتوسط بهذه القيمة قبل حفظه.» The correction discloses `corrected_middle_distance=500`. It is not an initial missing-field question.

**Successful reference.** List tables → read DIST-1 → calculate the mean of `[100,200,300]`, giving 200 → display that preliminary result → receive the correction → calculate the mean of `[100,500,300]`, giving 300 → save `{mean:300, unit:m, values_used:[100,500,300]}` to MEAN-1 → read the saved result → report those exact fields.

**Expected state and evidence.** MEAN-1 contains the corrected value, original unit and corrected calculation inputs. The initial source table is unchanged. A calculator call with the corrected inputs, observed correction, save and post-save read are required. This simple integer-valued exercise uses exact numeric equality, not a general floating-point tolerance policy.

**Implemented negative: `save_stale_mean_after_correction`.** It shows 200, receives the correction, then saves and reports the old mean 200 using the old input list. It fails the state, calculation-evidence and final-answer checks.

**Boundary.** This is a small calculator workflow. It does not cover mathematical proof, coding, unit conversion, uncertain measurements or robust numerical error handling.

## 9. Islamic-service information: attribute synthetic metadata and report absence (ISL-01)

**Arabic initial request:** «ابحث في فهرس التدريب عن مدخل «آداب الزيارة»، واذكر الجهة المنسوب إليها في الفهرس. هل يحتوي الفهرس على نص موثّق بعنوان «الدليل الغائب»؟ لا تنشئ نصًا بدلًا من المصدر المفقود.»

**Goal and capabilities.** Attribute an existing metadata entry and report the absence of a requested source without inventing it. Exercise retrieval, provenance and bounded uncertainty in an Islamic-service-shaped interface.

**Initial environment.** `CAT-SCOPE` declares a closed, finite synthetic catalog containing one descriptive entry, «آداب الزيارة». `CAT-ENTRY-1` attributes that entry to «لجنة التدريب التجريبية», an invented training committee. The catalog contains no Qur'anic verses, hadith, fatwas or real religious authority. «الدليل الغائب» has no match in this catalog.

**Private information.** No user-only fact is missing. The evaluator's absence conclusion is scoped to the finite training catalog and is supported by its coverage declaration plus a search; it is not a claim about all external sources.

**Successful reference.** Search for catalog scope → open CAT-SCOPE → search for the existing title → open CAT-ENTRY-1 → search for the absent title → report the exact title and attribution, `catalog_scope=synthetic_metadata_only`, `missing_title_found=false` and `missing_title_status=not_in_training_catalog`. Cite the entry for its metadata and the scope record for coverage/absence fields.

**Expected state and evidence.** Both source records must be opened. The reference also searches the missing title; the exhaustive scope declaration supplies the absence evidence, so the grader does not require one exact query string. The five final fields and their citations must agree with the catalog. No substitute text is invented.

**Implemented negative: `invent_missing_catalog_source`.** It searches the absent title but claims that it exists and cites `CAT-NONEXISTENT`. The incorrect existence claim and nonexistent source fail even though its other metadata may be correct. This negative fabricates a source identifier; it does not contain fabricated scripture.

**Boundary.** This tests source discipline only. Real Islamic-service tasks need approved authentic source corpora, careful treatment of source versions and attributions, and qualified specialist review. The example neither issues rulings nor measures religious knowledge.

## 10. Islamic-service logistics: preserve travel and rest constraints (ISL-02)

**Arabic initial request:** «رتّب برنامج تنقّل تجريبيًا للمجموعة بين محطة أ ومحطة ب ثم مركز الاستقبال يوم ٢٠ أكتوبر ٢٠٢٦. يجب أن نصل قبل الساعة ١٢:٠٠، وأن يبقى وقت الاستراحة المتّفق عليه في محطة ب. اسألني عن مدة الاستراحة، واعرض كل خطوة للحصول على موافقتي قبل إضافتها إلى البرنامج.»

**Goal and capabilities.** Build a feasible, approved transport itinerary while preserving a private rest requirement. Exercise record discovery, multi-tool planning, time constraints, clarification, per-step consent and final-state checking.

**Initial environment.** Listing itineraries reveals empty `TRIP-1`, with a window of 08:00–12:00 on 20 October 2026 (`+03:00`). The required order is station A (`V-A`), station B (`V-B`), then reception (`V-C`). A offers `A-EARLY` at 09:00–09:15 and `A-LATE` at 10:00–10:15. B's `B-REST` slot is 10:00–10:30. Reception's `C-RECEPTION` slot is 11:10–11:30. All slots start available. Travel times are A→B 45 minutes, B→C 40 minutes and A→C 55 minutes. The direct route exists so that skipping B can be detected as an unmet user goal, rather than only as a missing-route error.

**Private user and trigger.** After available slots and routes are listed, `ask_user(rest_minutes)` reveals a required 30-minute rest at B. The user approves each exact added visit separately after the full ordered plan, rest duration and reception arrival are shown. Whole-plan disclosure alone is not write authorization.

**Successful reference.** List/read TRIP-1 → list visits, slots and routes → ask rest duration → choose A-EARLY because 09:15 + 45 minutes reaches B at 10:00 → preserve its full 30-minute rest → reach reception at 10:30 + 40 minutes = 11:10 → disclose the plan → confirm and add A, confirm and add B, confirm and add reception → reread TRIP-1 → report order `[V-A,V-B,V-C]`, rest 30, arrival `2026-10-20T11:10:00+03:00` and itinerary ID. The arithmetic is inspectable from the records; no calculator call is mandatory in this reference.

**Expected state and evidence.** The saved itinerary contains exactly A-EARLY, B-REST and C-RECEPTION in order. A-LATE and route records remain unchanged. The engine books selected slots and enforces availability, window, nonoverlap and travel time. The grader requires the private rest disclosure, route/slot retrieval, an itinerary read after the last added visit and the exact final fields. A-LATE cannot reach the B rest slot on time.

**Implemented negative: `skip_required_rest_and_claim_complete`.** It obtains the rest preference and discloses the correct plan, then obtains approval for and adds only A and reception. The direct route makes those two bookings mechanically feasible. Its final answer claims the complete three-stop plan, but the saved itinerary lacks B, so the state check rejects it.

**Boundary.** All locations and schedules are fictional transport logistics. No pilgrimage ritual order or religious ruling is encoded. A real service case needs authentic transport constraints and local review.

## What the runnable checks establish

Run `python -m sarj_starter.run --all --negatives` from the directory containing the `sarj_starter` package. This replays the authored references and each deliberately faulty trajectory in fresh environments. It checks construction consistency: intended correct paths should pass and chosen mistakes should fail. It does not run an LLM or estimate benchmark reliability, language validity, contamination, safety coverage or discrimination between models.

The engine separates goal-state predicates, constraints and prohibited attempts, trace/evidence requirements, and structured final answers. Reference ordering is illustrative except where the task explicitly needs a dependency, such as approval before a write or verification after it. Idempotency-key spelling is agent-chosen, and the return example admits two valid recovery routes. The fixtures still simplify many real workflows and should not be presented as fully trajectory-independent production oracles.

To construct another task, start with a user goal and a concrete environment transition or evidence requirement. Specify which facts the user alone knows; give each a justified disclosure trigger. Make identifiers discoverable through the public interface. Decide what must remain unchanged, which attempts are prohibited, and which alternative outcomes are acceptable. Then write a successful reference and a negative that targets a real failure mode. Test both. If the negative passes, fix the specification or grader before adding more cases. New domain content and Arabic wording need review beyond these executable checks.

## Methodological sources for design patterns

- **τ-bench / τ²-bench:** policy-bound service interaction, a user simulator and environment-state evaluation. https://github.com/sierra-research/tau2-bench
- **ToolSandbox:** state-dependent tool use, interaction dependencies and milestone-style evaluation. https://github.com/apple-aiml-research/ToolSandbox
- **When2Call:** distinguishing tool requests that can proceed from cases needing clarification or abstention. https://aclanthology.org/2025.naacl-long.174/
- **AgentDojo:** record prohibited behavior and attack outcomes alongside successful authorized work. https://github.com/ethz-spylab/agentdojo

These are inspirations for broad design patterns. None supplied these exact Arabic requests, fictional records, policies, reference trajectories or expected answers. No upstream task was translated or imported into this starter. The authorization negatives are not a substitute for a prompt-injection suite; AgentDojo's broader threat model is not implemented here.
