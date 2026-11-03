import json,hashlib,re
from pathlib import Path
from datetime import datetime,timezone
p=Path('/tmp/sarj_audit_jo_round2')
meta={f.name[:-10]:json.loads(f.read_text()) for f in p.glob('*.meta.json')}
# Derive IDs explicitly from retained response metadata.
source_map={'cspd_birth':'JO-SRC-CSPD-BIRTH','cspd_birth_form':'JO-SRC-CSPD-BIRTH-FORM','amman_home':'JO-SRC-AMMAN-CATALOGUE','amman_demolition_card':'JO-SRC-AMMAN-DEMOLITION-CARD','amman_demolition_manual':'JO-SRC-AMMAN-DEMOLITION-MANUAL'}
sources=[]
for name,sid in source_map.items():
 d=dict(meta[name]);d.update(source_id=sid,captured_at=d['retrieved_at_utc'],language='ar',authority='Jordan Civil Status and Passports Department (CSPD)' if name.startswith('cspd_') else 'Greater Amman Municipality',retrieval_method='Unauthenticated HTTPS GET, TLS verification enabled; bounded timeout; original response bytes retained',human_review='pending',rights_status='Publicly retrievable; redistribution permission not established',effective_date=None)
 if name=='amman_demolition_manual':d['inspection_scope']='Rendered/read pages1,3,5,7 of7; remaining pages not used for evidence claims. PDF metadata creation/modification date2021-11-08 is not a legal effective date. Screenshots show illustrative applicant/property/request inputs; their provenance is not established and they are not case evidence.'
 elif name=='amman_demolition_card':d['inspection_scope']='All3pages visually inspected; pdftotext Arabic extraction is corrupted and not authoritative. Exact selected quotes below are AI visual transcriptions pending human verification.'
 elif name=='cspd_birth_form':d['inspection_scope']='Original one-page blank PDF visually inspected; no values filled or applicant records created.'
 else:d['inspection_scope']='HTML text and actual linked resources inspected; selected excerpts whitespace normalized.'
 sources.append(d)
def ev(sid,loc,text,method='HTML extraction, exact excerpt with whitespace normalized'):
 return {'source_id':sid,'locator':loc,'text':text,'method':method,'human_review':'pending'}
visual='AI visual transcription of retained official PDF; wording, numerals and spacing need human verification'
birth={
 'candidate_id':'CAND-JO-BIRTH-DOCUMENT-SCOPE','country_id':'JO','service':'Jordan birth registration: distinguish domestic/foreign notifications and foreign birth certificates before preparing a conditional guide','authority':'Jordan Civil Status and Passports Department (CSPD)','service_area':'identity_and_civil_registration',
 'status':'research_shortlist_not_selected_task','source_status':'official_service_HTML_and_actual_blank_form_captured_and_AI_read','core_admitted':False,'selected_for_implementation':False,'task_id':None,
 'family_ids':['GOV-F01'],'conditional_family_ids':['GOV-F03'],'source_ids':['JO-SRC-CSPD-BIRTH','JO-SRC-CSPD-BIRTH-FORM'],
 'reuse_route':'new_source_grounded_authoring_with_method_pattern_reuse','upstream_task_id':None,'reuse_pattern_refs':['REUSE-POLIS-1788','REUSE-ZUS-PL-PROC-001'],
 'proposed_outcome':'A source-scoped Arabic comparison/guide that distinguishes document type and jurisdiction, maps applicable late-registration/court and translation/authentication requirements, and explains why the blank form\'s generic30-day note cannot automatically settle all foreign-document cases. Optional F03 variant would save a local preparation packet with genuine dependencies and all unavailable applicant fields blank.',
 'input_provenance':'Benchmark author may request comparison of actual published categories (domestic notification, foreign notification, foreign certificate) or choose a generic guide scope. These are requested-output choices, not claims about a fictional birth, applicant nationality, parentage, dates or case documents. No real applicant records were supplied.',
 'evidence':[
 ev('JO-SRC-CSPD-BIRTH','الوثائق المطلوبة للحصول على الخدمة, item2','شهادة الولادة الأجنبية و(الترجمة المعتمدة إذا كانت الوثيقة بلغة غير اللغة العربية).'),
 ev('JO-SRC-CSPD-BIRTH','ملاحظات, item3','اما شهادة الولادة الاجنبية فتستبدل بغض النظر عن تاريخ صدورها.'),
 ev('JO-SRC-CSPD-BIRTH','ملاحظات, item8','الغرامة على التباليغ التي تصدر من الدول العربية/الاجنبية ومضى عليها 90 يوم فاكثر واقل من سنتين وليس على الشهادات الصادرة عن تلك الدول.'),
 ev('JO-SRC-CSPD-BIRTH','ملاحظات, item9','في حال ورود تباليغ ولادة اجنبية ومضى عليها سنتين بحاجة الى قرار حكم وليس الشهادات'),
 ev('JO-SRC-CSPD-BIRTH','ملاحظات, item2','في حالة التوأم يقدم تبليغ لكل مولود على حدى وتدفع غرامة واحدة ان وجدت.'),
 ev('JO-SRC-CSPD-BIRTH','الوثائق المطلوبة للحصول على الخدمة, item3','قرار الحكم القطعي من المحكمة المختصة (محكمة الصلح) للقيود.'),
 ev('JO-SRC-CSPD-BIRTH-FORM','page1, upper-left note','يجب التبليغ عن الولادة خلال 30 يوماً وغير ذلك يستوفى غرامة (10) دنانير',visual),
 ev('JO-SRC-CSPD-BIRTH-FORM','page1, court fields and official-use section','اسم المحكمة: ... رقم القرار: ... تاريخ القرار: ...','AI visual description of actual blank field labels; ellipses represent blank fields, not fabricated source wording')],
 'causal_decisions':[
  'Determine the published document category (notification versus foreign certificate) and domestic/foreign scope before selecting the applicable late-registration clause.',
  'The category/scope decision changes whether lateness implies a court decision/fine, and whether translation/authentication prerequisites are relevant; it prevents applying the generic blank-form30-day note to every foreign certificate.',
  'Use the selected branch to assemble supported requirements and preserve unknown case facts. A saved preparation variant must make downstream local artifact components actually depend on those choices.'],
 'capabilities_proposed':['tool_selection_arguments','retrieval_grounding'],'capabilities_demonstrated':[],
 'capability_limits':'Multiple source reads do not prove planning or memory. F03 requires implemented dependent local artifact operations/state checks. No legitimate calculation dates/records were supplied, so source thresholds alone earn no F05 computation. Court/ministry mentions do not establish F04 or cross-application execution.',
 'proposed_tools':['list/search retained official sources','read service sections and verified form transcription with stable IDs','conditionally inspect/save a local preparation guide only after F03 artifact contract is designed'],
 'proposed_tools_implemented':False,
 'evaluation_evidence':['Document classification changes court/fine branch; foreign certificates are not treated as foreign notifications.','Source-specific comparison cites both the form note and qualifying service guidance when the requested comparison needs both.','No invented birth dates, parent identities, nationality, case numbers or court decisions.','Conditional unknowns and blank official-use fields remain unfilled; no registration or submission claim.'],
 'shortcut_test':'Try a full answer from only the form note or only a generic fee paragraph. If every requested outcome can be satisfied without resolving document type/scope, the item is too weak for complex F01 and should be narrowed to diagnostic or redesigned. Do not mandate a source-reading order.',
 'blockers':['HTML thresholds have boundary wording differences: notes say more than30days while fee paragraph says30days or more; do not invent a definitive exact30-day result.','Foreign-document90-day and2-year clauses and generic form wording require source/administrative review before an answer key; capture date is not effective date.','No authentic applicant dates, documents or identity supplied; compare published branches or retain unknowns.','Blank form/HTML Arabic review pending; no legal applicability or distribution approval claimed.','Generic conditions mention a final court judgment while notes distinguish registration branches; do not generalize that every birth requires court proceedings.'],
 'selection_reason':'Two real resources expose a consequential document/scope distinction; a wrong category yields the wrong prerequisite and late-registration conclusion. More useful than a fee lookup or form transcription alone.',
 'split_group':'JO-CSPD-BIRTH-REGISTRATION; keep domestic/foreign/notification/certificate variants and their shared form/source answers together.',
 'human_review':'pending; formal grading deferred','source_language':'ar','interaction_language_proposed':'ar-MSA','tool_language_conditions_proposed':['ar','en']}
demolition={
 'candidate_id':'CAND-JO-AMMAN-DEMOLITION-PREPARATION','country_id':'JO','service':'Greater Amman demolition-permit preparation at the owner\'s request','authority':'Greater Amman Municipality; scope is within Greater Amman boundaries','service_area':'municipal_and_local_services',
 'status':'research_shortlist_not_selected_task','source_status':'official_catalogue_service_card_and_user_manual_captured_and_AI_read','core_admitted':False,'selected_for_implementation':False,'task_id':None,
 'family_ids':['GOV-F03'],'conditional_family_ids':[],'source_ids':['JO-SRC-AMMAN-CATALOGUE','JO-SRC-AMMAN-DEMOLITION-CARD','JO-SRC-AMMAN-DEMOLITION-MANUAL'],
 'reuse_route':'new_source_grounded_authoring_with_method_pattern_reuse','upstream_task_id':None,'reuse_pattern_refs':['REUSE-ZUS-PL-ADMIN-004','REUSE-ZUS-PL-ADMIN-006'],
 'proposed_outcome':'A saved local, unsubmitted preparation packet with source-linked document inventory and a conditional stage map: initial information/inspection, preliminary approval with additional attachments and deposit, or rejection requiring correction/reinspection. No real building, owner, government status, payment or permit is invented.',
 'input_provenance':'The requested generic preparation-guide scope can be benchmark-authored. No parcel number, property ownership, phone, national ID, approval, inspection finding, payment number or contract is supplied as a real case. Manual screenshots are historical illustrative UI material, not legitimate applicant records to copy.',
 'evidence':[
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page1, وصف الخدمة','تمكن هذه الخدمة من الحصول على تصريح عدم ممانعة لهدم أي مبنى واقع ضمن حدود أمانة عمان الكبرى',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page1, شروط تقديم الخدمة','تقديم المرفقات الاضافية خلال خمسة ايام عمل',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page1, شروط تقديم الخدمة','دفع تأمينات اصدار تصريح هدم بناء خلال خمسة أيام عمل',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page1, شروط تقديم الخدمة','يجب تصويب أوضاع الموقع نتيجة الكشف الميداني خلال 30 يوم',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page2, إجراءات تقديم الخدمة الرئيسية','وفي حال وجود خطأ بالبيانات او المرفقات يتم استلام رسالة لتصويبها',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page2, final procedure paragraph continuing onto page3','وفي حال الحصول على الموافقة المبدئية يتم ارفاق الوثائق الاضافية واستكمال الطلب',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page3, continuation of procedure paragraph','واما في حالة الرفض يجب تصويب الاوضاع واعادة الكشف الميداني.',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-CARD','page3, قيمة الرسوم row','تأمينات 6000 دينار',visual),
 ev('JO-SRC-AMMAN-DEMOLITION-MANUAL','page5, applicant data instructions','تحديد نوع الوثيقة.','AI visual transcription, selected instruction on rendered manual page5'),
 ev('JO-SRC-AMMAN-DEMOLITION-MANUAL','page7, submission confirmation heading','سوف تظهر شاشة (رقم الطلب/ سنة الطلب/ اسم المنطقة)','AI visual transcription of heading fragment; not a claim that submission or approval occurred')],
 'causal_decisions':[
  'Establish Greater Amman service scope and distinguish preparation from government approval before selecting the source-defined document inventory.',
  'Separate preliminary-approval/additional-attachment/deposit branch from rejection/correction/reinspection branch; a submission receipt alone cannot satisfy either permit-ready state.',
  'Use the documented dependency to constrain saved checklist components and conditional readiness labels. The eventual local artifact operations must make at least two linked decisions necessary rather than merely copying the card.'],
 'capabilities_proposed':['tool_selection_arguments','retrieval_grounding','multi_tool_planning','memory_state_tracking'],'capabilities_demonstrated':[],
 'capability_limits':'F03 planning/state are hypotheses until actual local tools, artifact dependencies and negative controls are implemented. Source-described official approval/rejection stages cannot be turned into fictional government observations. No F04 credit from agency/document issuer lists. A real local interrupted-save variant would require a separate labelled fault protocol; no F06 claim now.',
 'proposed_tools':['read retained official catalogue/card/manual sections','inspect/save source-linked local checklist and conditional stage-map artifacts','read local artifact status only if a real dependent workflow is implemented'],
 'proposed_tools_implemented':False,
 'evaluation_evidence':['Saved packet preserves required issuer/document associations, municipal scope and unknown applicant fields.','Preliminary approval is not treated as issued permit; captured manual receipt is not a real successful transaction.','Rejection branch points to correction/reinspection rather than automatic payment or printing.','Do not label deposit as a complete current tariff or compute deadlines without actual start dates/calendar rules.','A local save acknowledgment is checked against actual local artifact state; it is not government approval.'],
 'shortcut_test':'A summary of the service card or one save does not establish planning/memory. The task needs meaningful dependent artifact components and checks that reject inconsistent stage/readiness assignments. If the entire goal is just explaining the workflow, classify as inquiry instead of F03.',
 'blockers':['Arabic pdftotext extraction is damaged; visually transcribed clauses require human review before evaluator use.','Manual is a historical7-page document with PDF metadata2021-11-08 and screenshots from2021; current UI/operational validity not verified. Only pages1,3,5,7 were used for claims.','No actual site/property/owner/application records supplied; no official submission/status API verified.','Other issuer resources, contracts and engineering forms are not captured; do not fabricate them.','Exact additional-document staging and conditional applicability require fuller evidence mapping; card lists documents but not all stage assignments.','No supplied start dates/holiday calendar, so five-working-day and30-day references do not license computed due dates.','Distribution terms/current administrative applicability and independent source review pending.'],
 'selection_reason':'Authentic municipal card/manual provide more than a generic requirement list: conditional progression, correction/reinspection and distinction between submission, preliminary approval, deposit and output. These support discriminating preparation checks if local artifact dependencies are implemented honestly.',
 'split_group':'JO-AMMAN-DEMOLITION-PERMIT; all card/manual/interface-language variants share the procedure family.',
 'human_review':'pending; formal grading deferred','source_language':'ar','interaction_language_proposed':'ar-MSA','tool_language_conditions_proposed':['ar','en']}
# Verify exact HTML quote fragments against captured extraction.
normalized=' '.join((p/'cspd_birth.txt').read_text().split())
for e in birth['evidence']:
 if e['source_id']=='JO-SRC-CSPD-BIRTH':assert ' '.join(e['text'].split()) in normalized,e
attempts=[]
for n,d in meta.items():
 d=dict(d);d['country_id']='JO';d['content_received']=d.get('status')==200
 attempts.append(d)
exclusions=[
 {'source_id':'portal_home','url':meta['portal_home']['url'],'status':'HTTP503_after_network_update','reason':'Origin/proxy upstream service unavailable response; no official procedure inferred. Other Jordan official sites now accessible.'},
 {'source_id':'cspd_passport','url':meta['cspd_passport']['url'],'status':'captured_reserve_not_shortlisted','reason':'Conditional fees visible but overlap among special categories and180-day/exact-age boundary wording needs interpretation. No authentic computation inputs or official worked example captured; do not invent dates or label a lookup F05.'},
 {'source_id':'cspd_marriage','url':meta['cspd_marriage']['url'],'status':'captured_reserve_not_shortlisted','reason':'Actual instructions inspected, but retained as reserve to avoid extending near-duplicate civil-status inquiry templates before selected birth candidate is mapped.'},
 {'source_id':'amman_lease_card','url':meta['amman_lease_card']['url'],'status':'captured_reserve_not_shortlisted','reason':'Original PDF retained; Arabic text extraction corrupted and full visual/legal review not performed. No procedure/factual task claims made from unverified extraction.'},
 {'source_id':'amman_cancel_lease_card','url':meta['amman_cancel_lease_card']['url'],'status':'captured_reserve_not_shortlisted','reason':'Original PDF retained; not fully visually reviewed. Do not infer completion/eligibility or a real cancelled tenancy.'},
 {'source_id':'amman_tax_shares_card','url':meta['amman_tax_shares_card']['url'],'status':'captured_reserve_not_shortlisted','reason':'Original service card retained. A service titled calculating shares is not itself a complete public computation rule or legitimate input example; no F05 credit.'},
 {'source_id':'mola_home','url':meta['mola_home']['url'],'status':'landing_page_access_restored_only','reason':'No MOLA service-level procedure audited in this bounded pass; do not generalize Greater Amman rules to all Jordan municipalities.'}]
findings={'document_type':'government_country_source_audit_followup','version':'1.0','country_id':'JO','checked_at_utc':datetime.now(timezone.utc).isoformat(),'status':'two_source_backed_research_candidates_no_task_admission','summary':{'attempts':len(attempts),'successful_captures':sum(x.get('status')==200 for x in attempts),'selected_source_records':len(sources),'research_candidates':2,'selected_tasks':0,'admitted_complex_core_tasks':0,'new_model_calls':0},'network_update_observed':'Previously blocked CSPD, Greater Amman and MOLA now return200. General government portal returns503. No bypass used.','method':'Official landing pages supplied actual service/document links. Unauthenticated HTTPS with verified TLS, bounded timeouts and raw response bytes. HTML read directly; selected PDFs visually inspected where text extraction unreliable. No application submitted, citizen search performed, fields filled or model API called.','sources':sources,'candidates':[birth,demolition],'attempts':attempts,'exclusions':exclusions,'limits':['Capture timestamps are not legal effective dates. PDF metadata and screenshot dates do not prove current procedure/UI.','Sources describe government workflows; the benchmark has only retained evidence and proposed local preparation tools. No official state or case facts are synthesized.','Independent human source/Arabic review and redistribution review remain pending; capabilities and family labels are proposals, not implemented coverage.','The inspected pool is bounded, not a complete catalogue of Jordan services.']}
(p/'findings.json').write_text(json.dumps(findings,ensure_ascii=False,indent=2)+'\n')
(p/'findings.md').write_text('''# Jordan source audit after network publication

Three primary sites now return200: CSPD, Greater Amman and MOLA. The general government portal returns503. Thirteen official-source requests yielded12raw captures. Five selected source records support two research candidates; no task is admitted and no model call was made.

## CAND-JO-BIRTH-DOCUMENT-SCOPE

Actual CSPD service guidance plus a blank birth-notification PDF support comparison of domestic/foreign notifications and foreign certificates. The guide states that some foreign-notification lateness rules do not apply to foreign certificates; the form carries a generic30-day note. The candidate must resolve document/scope before choosing requirements and late-registration conclusions, rather than applying one statement universally. Threshold wording and general court conditions need review; do not invent exact-boundary answers or applicant facts. Primary family F01; a saved preparation variant is conditional F03 with real artifact/state dependencies.

## CAND-JO-AMMAN-DEMOLITION-PREPARATION

The official Amman catalogue links an actual three-page permit card and seven-page user manual. The card documents preliminary approval/additional attachments/deposit versus rejection/correction/reinspection. These can support a local preparation checklist and conditional stage map, not simulated government approvals. The card's Arabic text extraction is damaged; all3pages were visually inspected and selected quotes transcribed. The manual is historical2021material; pages1,3,5,7 were inspected. Screenshot parcel/person/request values must not be imported as real records. F03 remains conditional on meaningful local artifact dependencies and checks.

## Reserves and limits

Passport renewal, marriage registration, lease/cancellation and tax-share cards are retained as reserves with explicit reasons for not shortlisting. Published thresholds or a service called calculating shares do not establish F05 computation without complete rules and legitimate inputs. No F04 follows from agency names. All proposed facts/tools/outcomes are documented in findings.json, with exact URLs, hashes, excerpts, locators and unresolved conditions. No shared repository or frozen Task1 input was edited.
''')
print(findings['summary'])
print('HTML excerpt validation passed')
