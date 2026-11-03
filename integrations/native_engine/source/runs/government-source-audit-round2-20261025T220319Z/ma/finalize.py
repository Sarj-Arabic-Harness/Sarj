import json,hashlib,pathlib,datetime
r=pathlib.Path('/tmp/sarj_audit_ma_round2')
records={p.stem:json.loads(p.read_text()) for p in r.glob('*.json') if p.stem!='findings'}
def source(name,sid,language,authority,title,notes):
 x=records[name].copy();x.pop('links',None);x.update(source_id=sid,captured_at=x['fetched_at_utc'],language=language,authority=authority,title=title,inspection_notes=notes,human_review='pending',redistribution_status='Not established; public accessibility does not establish redistribution permission.',capture_date_is_effective_date=False)
 return x
sources=[
 source('idarati_infos','MA-SRC-IDARATI-INFO','fr','Ministry of Digital Transition and Administrative Reform, via Idarati national portal','Information page for law55-19 implementation','HTML inspected. Use as official explanatory/discovery page, not a substitute for original legislation. French/ar decree links point to same Arabic PDFs. Law-download label points to a circular, not statute.'),
 source('idarati_doc_3','MA-SRC-DECREE-2-22-141','ar','Moroccan Official Bulletin, decree by Head of Government and responsible ministers; distributed by Idarati','Decree2.22.141 of8May2023; Official Bulletin7194 of11May2023, pp4651–4653','All3PDF pages visually inspected; article text and nine-item municipal annex plus authority-issued certificate template. PDF extraction exists but source glyphs partly malformed; human transcription review pending.'),
 source('idarati_law','MA-SRC-CIRCULAR-D2794','ar','Morocco Interior Ministry, General Directorate of Territorial Communities','Interior circularD-2794, stamped21April2021, concerning application of law55-19 by territorial communities','14-page scanned circular, not law55-19 itself despite website download label. Pages1–2 visually inspected for receipt, route and deadline descriptions. Remaining pages captured but not fully audited. Date/wording transcription requires human review.'),
]
E=lambda sid,loc,text,method='AI visual transcription of retained official PDF; human verification pending':dict(source_id=sid,locator=loc,text=text,method=method,human_review='pending')
candidate={
 'candidate_id':'CAND-MA-MUNICIPAL-SILENCE-CERTIFICATION','country_id':'MA','service':'Evidence-scoped municipal silence-as-consent and certification guidance for documented urban-planning acts, including building and habitation permits','authority':'Territorial communities/groups/bodies; wali or governor certification role documented in retained Interior circular and certificate template','service_area':'municipal_and_local_services','status':'research_shortlist_not_selected_task','selected_for_implementation':False,'core_admitted':False,'task_id':None,'family_ids':['GOV-F01'],'conditional_family_ids':['GOV-F03'],'source_ids':[x['source_id'] for x in sources],'source_status':'official explanatory HTML and original circular/decree PDFs captured; relevant pages AI-read; human/source-currentness review pending','source_language':'ar original circular/decree; fr explanatory portal page','interaction_language_proposed':'ar-MSA','tool_language_conditions_proposed':['ar','en'],
 'reuse_route':'new_source_grounded_authoring_using_inspected_method_patterns','upstream_task_id':None,'reuse_pattern_refs':['REUSE-ZUS-PL-ADMIN-004','REUSE-ZUS-PL-PROC-001','REUSE-POLIS-1788'],
 'evidence':[
 E('MA-SRC-IDARATI-INFO','Considération du silence','La considération du silence de l’administration au sujet des demandes des usagers, relatives aux actes administratifs, au terme du délai prévu, comme un accord et ce, pour une liste d’actes administratifs qui sera fixée par voie réglementaire.','HTML text extraction; exact whitespace-normalized quote'),
 E('MA-SRC-DECREE-2-22-141','PDFp1/Official Bulletin4651/article1','تحدد، بالملحق رقم 1 بهذا المرسوم، لائحة القرارات الإدارية الذي يعتبر بمثابة موافقة سكوت الجماعات الترابية أو مجموعاتها أو هيئاتها بخصوص الطلبات المتعلقة بها، بعد انقضاء الآجال المحددة لتسليمها.'),
 E('MA-SRC-DECREE-2-22-141','PDFp2/Official Bulletin4652/annex1, rows3 and7','رخصة البناء / رخصة السكن/شهادة المطابقة'),
 E('MA-SRC-DECREE-2-22-141','PDFp1/article3 opening','لا يعفي حصول المرتفق على الإشهاد بالسكوت المشار إليه في المادة 2 أعلاه، من أداء الرسوم أو الأتاوى أو الأجور عن الخدمات المقدمة المرتبطة بالقرار الإداري موضوع الإشهاد'),
 E('MA-SRC-DECREE-2-22-141','PDFp1/article5(a)','الآجال القصوى لمعالجة طلبات القرارات الإدارية التي تسلمها الجماعات الترابية ومجموعاتها وهيئاتها؛'),
 E('MA-SRC-DECREE-2-22-141','PDFp3/Official Bulletin4653/annex2 heading and signature field','نموذج الإشهاد بالسكوت المعتبر بمثابة موافقة / الإمضاء / السيد والي جهة ................. / السيد عامل عمالة أو إقليم .................'),
 E('MA-SRC-CIRCULAR-D2794','PDFp2/first paragraph','حيث يعتد بالتاريخ المضمن في هذا الوصل لتحديد مدى احترام آجال تسليم القرار وعند الاقتضاء لتطبيق مبدأ اعتبار سكوت الإدارة بمثابة موافقة أو لتقديم الطعون الإدارية'),
 E('MA-SRC-CIRCULAR-D2794','PDFp2/paragraph beginning كما أنه تم تأطير','أن يتقدم بطلب قصد تسليم القرار الإداري المعني ... الذي يتوجب عليه، داخل أجل 7 أيام من تقديم الطلب، تسليم المرتفق قرارا إداريا يفيد أن سكوت الإدارة هو بمثابة موافقة.','AI visual excerpt of longer paragraph; ellipsis omits authority list; human verification pending'),
 E('MA-SRC-CIRCULAR-D2794','PDFp2/next paragraph','في حالة عدم تسلمه لهذا القرار بعد انقضاء أجل 7 أيام المشار إليه أعلاه، يلجأ المرتفق إلى والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة قصد طلب الإشهاد بالسكوت المعتبر بمثابة موافقة.'),
 ],
 'proposed_outcome':'A cited Arabic guide/readiness table explaining which selected municipal acts are in the captured annex, what evidence and procedural steps the retained sources require before certification, who issues it, which financial obligations are not waived, and which current deadlines/rules remain unverified. A later F03 variant could save a local evidence/field checklist, not an official certificate.',
 'input_provenance':'Benchmark-authored requested service/output scope only. No applicant identity, filing date, receipt, municipal silence event, case number or eligibility fact supplied. Generic source-based guidance must not pretend an actual permit request exists or its period expired.',
 'causal_decisions':[
  'Identify municipal authority/act scope and annex membership before applying the generic silence-as-consent explanation; an act outside this annex cannot be treated as included by analogy.',
  'Distinguish initial filing receipt/date and expiry evidence from certification: the retained circular describes the subsequent municipal request and then wali/governor route if no document is delivered.',
  'That route determines which fields and records a readiness guide may request and who may issue the certificate; the official template is authority-issued and cannot be completed as if the assistant grants approval.',
  'Maintain the decree article3 financial-obligation condition and article5 unresolved exact-deadline dependence instead of claiming consent means all conditions/fees disappear.'
 ],
 'capabilities_proposed':['tool_selection_arguments','retrieval_grounding'],'capabilities_demonstrated':[],
 'capability_limits':'F01 complexity remains provisional until an outcome with two consequential dependent distinctions and shortcut checks is implemented. Merely quoting annex entries is a diagnostic. No F05/calendar score: no authentic filing/notification dates or complete current time rules supplied. F03 requires genuine local artifact/state dependencies; no F04 application execution, multi-turn, recovery or persistent-memory claim.',
 'proposed_tools':['list/search retained source catalogue','read page-addressable verified circular/decree passages','conditionally inspect/save local preparation checklist after artifact contract is designed'],
 'proposed_tools_implemented':False,
 'evaluation_evidence':['Annex membership and source scope correctly established, not universal silence-consent statement.','Receipt/date evidence not mistaken for issued approval/certificate.','Correct issuer and source-described procedural dependency; no forged certificate or filled personal/case fields.','Fees not declared waived by silence; exact current amounts not fabricated.','Current act-specific deadline and missing governing materials remain explicit.','Accept any evidence path sufficient for the requested outcome rather than requiring all captured pages or fixed reading order.'],
 'negative_controls':['Treat all municipal acts as automatically consented because the portal says silence can be agreement.','Treat a receipt as the official certificate or write as if the assistant/whoever is the issuing wali.','Invent an application date and calculate a definitive deadline from incomplete current rules.','Apply national-investment30-day general discussion to the selected municipal act without applicable source evidence.'],
 'blockers':['Human review of Arabic scan transcriptions and legal interpretation pending.','The linked14-page document is a2021Interior circular, not the full law55-19; underlying law articles12/19/20 and current amendments have not been independently captured/reconciled.','Exact applicable municipal delivery deadlines, extension conditions and current implementing ministerial decisions referred to in article5 are not established by this captured decree alone.','The actual Idarati detailed procedure catalogue endpoint procedures.idarati.ma is still proxy-blocked; selected visible service detail returned homepage content rather than a service specification.','No legitimate applicant records/dates supplied, so only generic or conditional readiness guidance is supported.','Redistribution terms for original government documents not established; local capture does not confer license.','A full task would need private fact mapping, executable tools, discriminating checks and construction review; research candidate is not admission.'],
 'selection_reason':'Actual municipal legal annex, actual authority-issued template and earlier Interior procedural explanation support a useful source-scope/certification dependency. One grouped candidate avoids counting each annex service as independent evidence; strongest available municipal evidence in this bounded Morocco pass.',
 'split_group':'MA-MUNICIPAL-LAW55-19-CERTIFICATION; group all annex1service variants, circular/decree/form derivatives and answer-revealing shared sources together.',
 'authoring_visibility':'Construction/evaluation record only. Do not expose source conclusions, expected answer or decision graph as model context/policy.',
 'tool_contract_boundary':'Retained evidence and optional local unsubmitted checklist only; no real filing, identity record, government account or issuance operation.'
}
attempts=[]
for name,x in records.items():
 a={k:v for k,v in x.items() if k!='links'};a['country_id']='MA'
 if name in ['consulat','consulat_www']:a['content_class']='HTTP200 rejection page; no consular procedure content'
 elif name in ['water_connection','procedures_locale_ar']:a['content_class']='homepage body rather than intended service page; no procedural facts credited'
 elif name in ['idarati_doc_4','idarati_doc_5']:a['content_class']='PDF captured; extraction reports damaged flate streams; content not inspected/credited'
 elif name=='idarati_js':a['content_class']='public site application code, discovery only'
 else:a['content_class']='captured response; substantive evidence only where identified in sources'
 attempts.append(a)
exclusions=[
 {'url':'https://consulat.ma/','reason':'HTTP200 response body says Request Rejected. No consular procedures verified. www variant returns same type of page; no bypass attempted.'},
 {'url':'https://www.passeport.ma/','reason':'HTTP503; no passport requirements reconstructed.'},
 {'url':'https://www.cnie.ma/','reason':'HTTP503; no identity requirements reconstructed.'},
 {'url':'https://www.service-public.ma/','reason':'HTTP403 after environment update; not prior CONNECT denial; no service content available.'},
 {'url':records['water_connection']['url'],'reason':'Catalogue linked actual water/electricity connection entry, but fetched detail body renders homepage; no service prerequisites inferred from title.'},
 {'url':records['procedures_api']['url'],'reason':'Public GET endpoint exposed in official HTML transfer state; new host procedures.idarati.ma still CONNECT403. Needs supported network addition; no catalogue task facts invented.'},
 {'url':records['idarati_doc_0']['url'],'reason':'30-day investment-act decree captured as reserve; annex not comprehensively reviewed. Do not equate presence here with municipal deadline or force F05 without legitimate inputs.'},
 {'url':records['idarati_doc_1']['url'],'reason':'Technical-expertise/public-inquiry extension decree captured as reserve; not sufficiently mapped for separate task.'},
 {'url':records['idarati_doc_2']['url'],'reason':'General silence-consent decree captured as reserve; do not mix its scope with territorial-community decree2.22.141 without legal mapping.'},
 {'url':records['idarati_doc_4']['url'],'reason':'French leaflet captured but text extraction gives damaged-stream errors; no substantive facts used.'},
 {'url':records['idarati_doc_5']['url'],'reason':'Arabic administration leaflet captured but text extraction gives damaged-stream errors; no substantive facts used.'}
]
d={'document_type':'government_source_followup_audit','version':'1.0','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'country_id':'MA','status':'one_source_backed_research_family_partial_access_restored','summary':{'attempts':len(attempts),'HTTP200_responses':sum(x.get('status')==200 for x in attempts),'candidate_source_records':len(sources),'research_candidate_families':1,'selected_or_admitted_tasks':0,'new_model_calls':0},'sources':sources,'candidates':[candidate],'attempts':attempts,'exclusions':exclusions,'new_required_domains':['procedures.idarati.ma'],'language_findings':['Original selected decree and circular are Arabic. Idarati explanatory site response was French.','Decree links labelled French and Arabic point to identical Arabic PDF URLs; preserve actual document language.','Procedure catalogue explicitly warns its French text is automatic translation and directs users to Arabic for official complete content.','Download label saying law55-19 actually opens a2021Interior circular applying it; preserve actual document type.'],'method':'Unauthenticated verified-TLS GET; actual page links resolved using HTML base href; raw bytes and SHA256 retained. PDF render inspection used for relevant original pages; derived PNG/text kept separately. No official transaction, applicant record or model call.','limitations':'Bounded research, not exhaustive country coverage or legal/currentness validation. No quota of candidates; one coherent municipal family is better supported than inventing civil-registration requirements from blocked sites.'}
for s in sources:assert hashlib.sha256(pathlib.Path(s['path']).read_bytes()).hexdigest()==s['sha256']
(r/'findings.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(r/'findings.md').write_text('''# Morocco source audit after environment publication

One source-backed research family: **CAND-MA-MUNICIPAL-SILENCE-CERTIFICATION**. The captured Arabic decree2.22.141 (8May2023, Official Bulletin7194of11May,pp4651–4653) identifies nine municipal acts including building and habitation/conformity permits, states fee obligations remain, and includes an actual authority-issued certificate template. A retained2021Interior circular explains receipt-date evidence and subsequent municipal/wali-governor steps. Proposed F01 is scoped evidence/route guidance; F03 remains conditional on a genuine local artifact contract. No calendar-computation or government-issuance claim.

Source URLs, raw-file hashes, exact clauses, proposed outcome/tools/checks and blockers are in findings.json. Scan transcriptions need human review. Full law/current amendments and applicable municipal deadlines remain uncaptured/unreconciled. Do not fill in a citizen, filing date, case number or issued certificate.

Important source-quality findings:

- Idarati labels both French and Arabic decree downloads with the same Arabic file. Actual selected source language is Arabic.
- The button labelled law55-19 downloads circularD-2794 (21April2021), not the statute itself.
- Consulat returns HTTP200 with Request Rejected content, not service evidence. Passport/CNIE return503; service-public returns403.
- The catalogue lists actual services, but fetched selected detail rendered homepage content. The official HTML exposes procedures.idarati.ma public-data endpoint, still blocked at proxyCONNECT403; this domain is the specific remaining network dependency.
- National investment/extension/silence decrees captured as reserves, not independent task candidates. Leaflets with damaged PDF streams supply no used facts.

No shared repository files, frozen task inputs, model experiments or government submissions were changed.
''')
print(d['summary'])
