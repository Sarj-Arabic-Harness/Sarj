"""Read authored task records and produce reproducible inventory figures/source ledger.

No task tools, simulators, evaluators, model APIs or network requests are executed.
Use: MPLCONFIGDIR=/tmp/sarj-matplotlib python3 scripts/summarize_dataset.py
"""
from __future__ import annotations
import collections
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.catalog import list_profiles
OUT = ROOT / 'docs/reports/dataset_200_2026-11-01'
DATE = '2026-11-01'
DOMAINS = {'islamic': 'Islamic services', 'commercial': 'Commercial support'}
COLORS = {'islamic': '#147879', 'commercial': '#C96A35'}
COUNTRIES = {'LB':'Lebanon', 'United Arab Emirates':'UAE'}
PROVIDERS = {
 'aladhan.com':'AlAdhan', 'aliftaa.jo':'Jordan Iftaa Department',
 'alkafeel.net':'Al Kafeel / Al-Abbas Holy Shrine', 'cpa.gov.eg':'Egypt Consumer Protection Agency',
 'docs.adyen.com':'Adyen', 'docs.salla.dev':'Salla', 'docs.stripe.com':'Stripe',
 'github.com':'Stripe', 'dws.gov.iq':'Iraqi Sunni Endowment',
 'ehsan.sa':'Ehsan', 'eservices.awqaf.gov.jo':'Jordan Awqaf / Zakat Fund',
 'hajj.gov.iq':'Iraqi Hajj Commission', 'help.shopify.com':'Shopify', 'shopify.dev':'Shopify',
 'mabarrat.org.lb':'Al Mabarrat', 'support.apple.com':'Apple',
 't.me':'Iraqi Cabinet media / Telegram', 'tanzil.net':'Tanzil',
 'ur.gov.iq':'Iraq Ur government portal', 'webapps.zakathouse.org.kw':'Kuwait Zakat House',
 'awqaf.gov.ae':'UAE Awqaf', 'bayynat.org.lb':'Bayynat', 'cst.gov.sa':'Saudi CST',
 'dar-alifta.org':'Egyptian Dar al-Ifta', 'darelfatwa.gov.lb':'Lebanese Dar al-Fatwa',
 'dhl.com':'DHL', 'ikea.com':'IKEA Saudi Arabia', 'jarir.com':'Jarir',
 'mcinet.gov.ma':'Morocco Ministry of Industry and Trade', 'nusuk.sa':'Nusuk',
 'sistani.org':'Office of Sayyid Ali al-Sistani', 'zakat.org.lb':'Lebanon Zakat Fund',
 'zakatml.org':'Zakat and Sadaqat House / Lebanon', 'zakah.om':'Oman Zakah',
 'reclamation.khidmat-almostahlik.ma':'Morocco consumer complaint portal',
}
TITLE_OVERRIDE = {
 '/faq-form/ar':'Inquiry form and follow-up instructions',
 '/about-us/ar':'Institution identity', '/terms-conditions/ar':'Terms and conditions',
 '/تكفل/':'Sponsorship services', '/zyara/':'Proxy ziyara registration',
 '/ar/appointment/booking':'Appointment booking', '/ar/Appointment/Booking':'Appointment booking (recorded URL case variant)',
 '/كيف-تتقدم-بشكوى':'Complaint submission guidance', '/ar-eg/كيف-تتقدم-بشكوى':'Complaint submission guidance',
 '/en/content/complaints':'Complaint routes (English)', '/ar/content/shkayat':'Complaint routes (Arabic)',
 '/assets/servicesguide/ServicesGuide-AR.pdf':'Arabic services guide',
 '/home/faq':'Frequently asked questions', '/periodicdonation':'Recurring donations',
 '/خدماتنا/':'Services', '/branches':'Branches', '/zakat-calculator':'Zakat calculator',
 '/utilities/':'Services and utilities', '/ar':'Zakah portal', '/ar/Public/Collection':'Collection services',
 '/library/':'Library and lending department', '/s/cabinetmedia/2867':'Recorded cabinet-media announcement',
 '/wp-content/uploads/2024/12/قسم-التوثيق.pdf':'Documentation department service card',
 '/index/show-eservice/51427/10055/org':'Recorded government service page',
 '/help/index.aspx':'Assistance portal', '/rawdah':'Rawdah services', '/service-details/173':'Recorded Nusuk service 173',
 '/arabic/send-question/':'Submit a religious inquiry', '/contents/view/details':'Hajj notice (recorded id=725)',
 '/content/56/Subscriptions.aspx':'Subscriptions', '/content/293/خدمة-الاشتراك-في-الواتساب-والتلغرام':'WhatsApp and Telegram subscriptions',
 '/F09_ZakatBenef_New.aspx':'Zakat assistance application', '/F13_ZakatCalcNew_New.aspx':'Zakat calculator',
 '/customer-care/warranty-policy':'Warranty policy', '/return-and-exchange':'Returns and exchanges',
 '/services/Telecom-Complaints-Escalation':'Telecom complaint escalation',
 '/text_license':'Quran text licence and attribution',
}

def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p, x): Path(p).write_text(json.dumps(x, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def walk_urls(x, path=''):
    if isinstance(x, dict):
        for k,v in x.items(): yield from walk_urls(v, path+'.'+k)
    elif isinstance(x, list):
        for i,v in enumerate(x): yield from walk_urls(v, path+f'[{i}]')
    elif isinstance(x, str):
        for u in re.findall(r'https?://[^\s<>\"\]]+', x): yield path, u.rstrip('.,;)')
def norm(u):
    q=urlsplit(unquote(u));return urlunsplit((q.scheme.lower(),q.netloc.lower(),q.path.rstrip('/'),q.query,q.fragment))
def provider(u): return PROVIDERS.get(urlsplit(u).netloc.removeprefix('www.'),urlsplit(u).netloc)
def label(u):
    p=unquote(urlsplit(u).path)
    if p in TITLE_OVERRIDE:return TITLE_OVERRIDE[p]
    if p.rstrip('/') in TITLE_OVERRIDE:return TITLE_OVERRIDE[p.rstrip('/')]
    if not p.strip('/'):return 'Portal'
    if 'ikea.com' in u:
        return ('Return and mattress-exchange policy' if 'return-policy' in p else 'Online-store terms')+(' (Arabic)' if '/ar/' in p else ' (English)')
    if p.endswith('Invoice.php'):return 'PHP SDK Invoice class'
    text=p.rstrip('/').split('/')[-1]
    text=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',text).replace('-',' ').replace('_',' ')
    if 'shopify' in u and any(q in p for q in ['/mutations/','/queries/','/enums/']):text+=' ('+('2026-10' if '/2026-10/' in p else 'latest')+')'
    return text[:1].upper()+text[1:]
def csv_write(p, rows, fields):
    with Path(p).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

def main():
    OUT.mkdir(parents=True,exist_ok=True);(OUT/'figures').mkdir(exist_ok=True)
    taxonomy=read(ROOT/'templates/taxonomy.json'); evidence={}
    def evidence_read(p):
        p=Path(p);evidence[str(p.relative_to(ROOT))]=sha(p);return read(p)
    pilot_reviews=evidence_read(ROOT/'docs/task_reviews.json')['reviews']
    pilot_approved={x['task_id'] for x in pilot_reviews if x.get('status')=='approved' and x.get('review_kind')=='task_content'}
    items=[]
    for p in list_profiles():
        package=ROOT/(p['package'] or 'domains/'+p['domain'])
        task_file=package/('task.json' if p['package'] else 'tasks.json')
        evidence_read(task_file)
        items.append((p['task'],package,'B01',p['task']['task_id'] in pilot_approved))
    for mf in sorted((ROOT/'curation').glob('batch_*/manifest.json')):
        manifest=evidence_read(mf)
        approval_ref=manifest['approval']
        if isinstance(approval_ref,dict):approval_ref=approval_ref['record_ref']
        approval=evidence_read(ROOT/approval_ref)
        for entry in manifest['packages']:
            package=ROOT/entry['path'];task=evidence_read(package/'task.json')
            approved=task['task_id'] in approval['approved_task_ids'] and entry['review_status']=='reviewed'
            items.append((task,package,manifest['batch'],approved))
    ids=[t['task_id'] for t,p,b,a in items]
    assert len(ids)==len(set(ids))==200
    rows=[];sources={};links=[]
    def add_source(url, role, task, batch, evidence_path, locator='', notes=None):
        k=norm(url)
        source=sources.setdefault(k,dict(url=url,normalized_url=k,provider=provider(url),title=label(url),roles=set(),task_ids=set(),batches=set(),domains=set(),evidence_files=set(),recorded_variants=set(),notes=[]))
        source['roles'].add(role);source['task_ids'].add(task['task_id']);source['batches'].add(batch);source['domains'].add(task['domain']);source['evidence_files'].add(evidence_path);source['recorded_variants'].add(url)
        record=dict(task_id=task['task_id'],batch=batch,domain=task['domain'],url=url,normalized_url=k,role=role,evidence_file=evidence_path,json_locator=locator)
        if record not in links:links.append(record)
        if notes is not None and not any(n['task_id']==task['task_id'] for n in source['notes']):source['notes'].append({'task_id':task['task_id'],'source_record':notes})
    for task,package,batch,approved in items:
        dc=task.get('domain_context',{});country=dc.get('country') or dc.get('jurisdiction') or 'Unspecified / fictional'
        country=COUNTRIES.get(country.split(';')[0].strip(),country.split(';')[0].strip())
        if country=='United Arab Emirates':country='UAE'
        tools=evidence_read(ROOT/task['environment']['tools_ref'])
        # Match runtime/environment.py: an absent allow-list exposes the
        # complete contract file (the two original pilot tasks use this form).
        allowed=task['environment'].get('allowed_tools',[t['name'] for t in tools])
        assert set(allowed)<=set(t['name'] for t in tools)
        source_file=package/'source_notes.json'
        notes=evidence_read(source_file) if source_file.exists() else None
        if notes:
            for loc,u in walk_urls(notes):
                role='identity_or_terms' if any(v in loc for v in ('identity_url','terms_url')) else 'task_reference'
                add_source(u,role,task,batch,str(source_file.relative_to(ROOT)),loc,notes)
        for loc,u in walk_urls(task.get('provenance',{}).get('source_refs',[])):
            add_source(u,'task_reference',task,batch,str((package/('tasks.json' if batch=='B01' and not (package/'task.json').exists() else 'task.json')).relative_to(ROOT)),'.provenance.source_refs'+loc)
        rows.append(dict(task_id=task['task_id'],batch=batch,domain=task['domain'],track=task['track'],country=country,
                         abilities=task['abilities'],task_types=task['task_types'],language=task['language']['variety'],
                         tool_count=len(allowed),tools=allowed,content_reviewed=approved,active_runtime=batch=='B01',
                         split=task['split'],source_note_file=str(source_file.relative_to(ROOT)) if notes else None,
                         package=str(package.relative_to(ROOT))))
    # Detect URLs actually embedded in the task environment but absent from source notes.
    # Do not turn synthetic attacker URLs into sources. The one observed extra is a
    # public complaint destination; record it separately from content references.
    supplemental_allow={'https://reclamation.khidmat-almostahlik.ma'}
    unclassified=[]
    for task,package,batch,approved in items:
        for fn in ('db.json','policy.md'):
            p=package/fn
            if not p.exists():continue
            evidence[str(p.relative_to(ROOT))]=sha(p)
            for loc,u in walk_urls(p.read_text()):
                if norm(u) not in sources:
                    if norm(u) in supplemental_allow:add_source(u,'service_destination',task,batch,str(p.relative_to(ROOT)))
                    else:unclassified.append(dict(task_id=task['task_id'],url=u,file=str(p.relative_to(ROOT))))
    assert not unclassified,unclassified
    assert sum(x['content_reviewed'] for x in rows)==200
    # Independently check per-task source fields against the selected batch index.
    for task,package,batch,approved in items:
        if batch=='B01':continue
        index_path=package.parents[1]/'source_index.json';idx=evidence_read(index_path)
        notes=read(package/'source_notes.json');selected=idx['sources'][notes['source_id']]
        for loc,u in walk_urls(selected):
            assert norm(u) in sources,(task['task_id'],u,'missing selected source')
    stats={'as_of':DATE,'base_tasks':len(rows),'content_reviewed':sum(r['content_reviewed'] for r in rows),
           'active_runtime_tasks':sum(r['active_runtime'] for r in rows),
           'domains':dict(collections.Counter(r['domain'] for r in rows)),
           'tracks':dict(collections.Counter(r['track'] for r in rows)),
           'countries':dict(collections.Counter(r['country'] for r in rows)),
           'language':dict(collections.Counter(r['language'] for r in rows)),
           'abilities':{k:sum(k in r['abilities'] for r in rows) for k in taxonomy['abilities']},
           'task_types':{k:sum(k in r['task_types'] for r in rows) for k in taxonomy['task_types']},
           'by_domain':{},'tool_count_histogram':dict(sorted(collections.Counter(r['tool_count'] for r in rows).items()))}
    for d in DOMAINS:
        subset=[r for r in rows if r['domain']==d]
        stats['by_domain'][d]={'tracks':dict(collections.Counter(r['track'] for r in subset)),
                               'countries':dict(collections.Counter(r['country'] for r in subset)),
                               'abilities':{k:sum(k in r['abilities'] for r in subset) for k in taxonomy['abilities']},
                               'task_types':{k:sum(k in r['task_types'] for r in subset) for k in taxonomy['task_types']}}
    source_list=sorted(sources.values(),key=lambda s:(s['provider'].casefold(),s['title'].casefold(),s['url']))
    for i,s in enumerate(source_list,1):
        s['source_id']=f'S{i:03}'
        for k in ('roles','task_ids','batches','domains','evidence_files','recorded_variants'):s[k]=sorted(s[k])
        s['linked_task_count']=len(s['task_ids'])
    stats['source_urls']={role:sum(role in s['roles'] for s in source_list) for role in ('task_reference','identity_or_terms','service_destination')}
    stats['source_urls']['total']=len(source_list)
    stats['tasks_with_external_references']=len({t for s in source_list if 'task_reference' in s['roles'] for t in s['task_ids']})
    stats['fully_synthetic_tasks_without_external_reference']=[r['task_id'] for r in rows if not any(r['task_id'] in s['task_ids'] and 'task_reference' in s['roles'] for s in source_list)]
    stats['task_reference_providers']=len({s['provider'] for s in source_list if 'task_reference' in s['roles']})
    providers={}
    for s in source_list:
        if 'task_reference' in s['roles']:providers.setdefault(s['provider'],set()).update(s['task_ids'])
    stats['tasks_by_source_provider']={k:len(v) for k,v in sorted(providers.items(),key=lambda z:(-len(z[1]),z[0]))}
    gaps=[r['task_id'] for r in rows if r['track']=='transactional_action' and 'stateful_transaction' not in r['task_types']]
    stats['metadata_findings']={'transaction_tasks_without_stateful_tag':gaps,
                               'country_unspecified':[r['task_id'] for r in rows if r['country']=='Unspecified / fictional'],
                               'zero_coverage_task_type_tags':[k for k,v in stats['task_types'].items() if not v],
                               'note':'Declared metadata, not empirically validated ability coverage. Existing reviewed labels are preserved.'}
    dump(OUT/'statistics.json',stats);dump(OUT/'source_inventory.json',source_list)
    csv_write(OUT/'tasks.csv',[{k:'; '.join(v) if isinstance(v,list) else v for k,v in r.items()} for r in rows],list(rows[0]))
    fields=['source_id','provider','title','url','roles','linked_task_count','task_ids','domains','batches','evidence_files']
    csv_write(OUT/'sources.csv',[{k:'; '.join(s[k]) if isinstance(s[k],list) else s[k] for k in fields} for s in source_list],fields)
    csv_write(OUT/'source_task_links.csv',links,list(links[0]))
    evidence['templates/taxonomy.json']=sha(ROOT/'templates/taxonomy.json')
    evidence['docs/benchmark_basis.md']=sha(ROOT/'docs/benchmark_basis.md')
    dump(OUT/'input_manifest.json',{'as_of':DATE,'counting_unit':'unique task_id; pilot once, no frozen package copies or dialect variants','generator_sha256':sha(__file__),'files_sha256':evidence})
    make_figures(rows,stats,taxonomy)
    make_report(rows,stats,source_list,taxonomy)
    (OUT/'README.md').write_text('''# Sarj 200-task inventory — 1 November 2026

Read-only inventory of the 10 active pilot tasks plus 190 authored expansion tasks.
All 200 have owner content approval; expansion execution and integration are pending.
The report counts declared labels, not demonstrated abilities or model scores.

- `report.html`: figures, interpretation, complete source list and benchmark-design references.
- `sources.html`: complete searchable list of recorded external references and source-to-task links.
- `figures/`: PNG and SVG figures for reuse.
- `tasks.csv`: one row per base task, with labels, jurisdiction, tools and status.
- `statistics.json`: aggregate counts and metadata findings.
- `sources.csv`: deduplicated recorded URLs, roles, providers and linked tasks.
- `source_inventory.json`: detailed source records, limitations and recorded URL variants.
- `source_task_links.csv`: each recorded URL occurrence with task and evidence location.
- `input_manifest.json`: hashes of local inputs used for this inventory.

Regenerate with `MPLCONFIGDIR=/tmp/sarj-matplotlib python3 scripts/summarize_dataset.py`.
Requires matplotlib. No model, tool implementation, simulator or network calls.

URL deduplication decodes percent escapes and ignores trailing slashes. Language,
path case, query strings and versioned endpoints remain distinct; counts are URLs,
not verified unique documents. Terms/identity pages and the complaint destination
are separate from task-content references. The ten design benchmarks are a
separate methodological bibliography, not evidence that samples were copied.
Source availability and rules were not rechecked on the web for this inventory.
''',encoding='utf-8')
    print(json.dumps(stats,ensure_ascii=False,indent=2))
    print('Saved report:',OUT/'report.html')


def make_figures(rows,stats,taxonomy):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                         'axes.spines.left':False,'axes.spines.bottom':False,'axes.titleweight':'bold','axes.titlepad':17,
                         'axes.labelcolor':'#42546A','text.color':'#162A40','xtick.color':'#526176','ytick.color':'#162A40',
                         'figure.facecolor':'white','axes.facecolor':'white','svg.fonttype':'none'})
    def save(fig,name):
        fig.savefig(OUT/'figures'/f'{name}.png',dpi=180,facecolor='white',bbox_inches='tight')
        svg=OUT/'figures'/f'{name}.svg'
        fig.savefig(svg,facecolor='white',bbox_inches='tight')
        svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
        plt.close(fig)
    def stacked(ax,keys,labels,kind,xmax=215):
        y=np.arange(len(keys));left=np.zeros(len(keys))
        for d in DOMAINS:
            vals=np.array([stats['by_domain'][d][kind].get(k,0) for k in keys])
            ax.barh(y,vals,left=left,height=.6,color=COLORS[d],label=DOMAINS[d])
            for i,v in enumerate(vals):
                if v>=11:ax.text(left[i]+v/2,i,str(v),ha='center',va='center',color='white',fontsize=10,fontweight='bold')
            left+=vals
        for i,n in enumerate(left):ax.text(n+3,i,f'{int(n)}',va='center',fontweight='bold')
        ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlim(0,xmax);ax.set_axisbelow(True);ax.grid(axis='x',alpha=.16);ax.tick_params(axis='y',length=0,pad=8);ax.set_xlabel('Number of base tasks')
    fig,(a,b)=plt.subplots(1,2,figsize=(13.5,6.7),gridspec_kw={'width_ratios':[1,1.4]})
    fig.suptitle('Sarj | 200 authored, content-reviewed tasks',x=.055,y=.99,ha='left',fontsize=21,fontweight='bold')
    fig.text(.055,.925,'100 Islamic services + 100 commercial support  •  20 batches of 10',fontsize=12,color='#526176')
    stacked(a,['grounded_inquiry','transactional_action'],['Grounded\ninquiry','Transactional\naction'],'tracks',110);a.set_title('Task tracks',loc='left');a.set_ylim(1.85,-.85)
    countries=sorted(stats['countries'],key=lambda c:-stats['countries'][c]);stacked(b,countries,[c.replace('Unspecified / fictional','Unspecified\nfictional store') for c in countries],'countries',49);b.set_title('Scenario jurisdictions',loc='left')
    handles,labels=a.get_legend_handles_labels();fig.legend(handles,labels,loc='lower left',bbox_to_anchor=(.055,.025),ncol=2,frameon=False)
    fig.text(.055,-.015,'Nine named countries; one fictional-store pilot has no assigned country. Country describes the scenario, not the source publisher.',fontsize=10,color='#526176')
    fig.subplots_adjust(left=.14,right=.95,top=.82,bottom=.16,wspace=.8);save(fig,'01_domains_tracks_countries')
    fig,(a,b)=plt.subplots(2,1,figsize=(11.7,11.9))
    fig.suptitle('What the task metadata covers',x=.04,y=.99,ha='left',fontsize=21,fontweight='bold')
    fig.text(.04,.956,'Declared tags • tasks can have multiple labels • not measured model performance',fontsize=11.5,color='#526176')
    abilities=sorted(stats['abilities'],key=lambda k:-stats['abilities'][k]);stacked(a,abilities,[taxonomy['abilities'][k] for k in abilities],'abilities');a.set_title('Abilities',loc='left')
    types=sorted(stats['task_types'],key=lambda k:-stats['task_types'][k]);stacked(b,types,[taxonomy['task_types'][k] for k in types],'task_types');b.set_title('Task-type tags',loc='left')
    fig.legend(*a.get_legend_handles_labels(),loc='lower left',bbox_to_anchor=(.04,.015),ncol=2,frameon=False)
    fig.text(.04,-.012,'Metadata check: 11 transactional-action tasks lack the stateful-transaction tag. Reviewed labels were not changed.',fontsize=10,color='#526176')
    fig.subplots_adjust(left=.32,right=.95,top=.89,bottom=.09,hspace=.43);save(fig,'02_abilities_and_types')
    fig,(a,b)=plt.subplots(1,2,figsize=(13.5,6.6),gridspec_kw={'width_ratios':[.85,1.35]})
    fig.suptitle('Tools and source concentration',x=.055,y=.99,ha='left',fontsize=21,fontweight='bold')
    fig.text(.055,.925,'Offered tools are counted per task; source-provider counts use distinct linked tasks.',fontsize=11.5,color='#526176')
    bins=sorted(int(k) for k in stats['tool_count_histogram']);bottom=np.zeros(len(bins))
    for d in DOMAINS:
        vals=np.array([sum(r['domain']==d and r['tool_count']==n for r in rows) for n in bins]);a.bar(bins,vals,bottom=bottom,width=.68,color=COLORS[d],label=DOMAINS[d]);bottom+=vals
    for x,n in zip(bins,bottom):a.text(x,n+1,str(int(n)),ha='center',fontweight='bold')
    a.set_xticks(bins);a.set_xlabel('Available service tools per task');a.set_ylabel('Tasks');a.set_title('Tool availability',loc='left');a.set_ylim(0,max(bottom)*1.18);a.grid(axis='y',alpha=.16);a.set_axisbelow(True)
    top=list(stats['tasks_by_source_provider'].items())[:10];y=np.arange(len(top));b.barh(y,[v for k,v in top],color='#526D8A',height=.6)
    for i,(k,v) in enumerate(top):b.text(v+.4,i,str(v),va='center',fontweight='bold')
    short={'Morocco Ministry of Industry and Trade':'Morocco industry ministry','Iraqi Cabinet media / Telegram':'Iraqi Cabinet media','Egyptian Dar al-Ifta':'Egyptian Dar al-Ifta','Iraqi Sunni Endowment':'Iraqi Sunni Endowment'}
    b.set_yticks(y,[short.get(k,k) for k,v in top]);b.invert_yaxis();b.set_xlim(0,max(v for k,v in top)*1.17);b.grid(axis='x',alpha=.16);b.set_axisbelow(True);b.tick_params(axis='y',length=0);b.set_xlabel('Distinct tasks citing provider');b.set_title('Ten most-used source providers',loc='left')
    fig.legend(*a.get_legend_handles_labels(),loc='lower left',bbox_to_anchor=(.055,.025),ncol=2,frameon=False)
    fig.text(.055,-.015,'Source-backed context is combined with fictional records and local rules. Provider counts may overlap.',fontsize=10,color='#526176')
    fig.subplots_adjust(left=.09,right=.95,top=.82,bottom=.17,wspace=1);save(fig,'03_tools_and_sources')


def make_report(rows,stats,sources,taxonomy):
    esc=lambda x:html.escape(str(x),quote=True)
    style='''body{max-width:1150px;margin:40px auto;padding:0 24px;font:16px/1.55 system-ui,sans-serif;color:#1b2d40;background:#fff}h1{font-size:35px;line-height:1.2}h2{margin-top:40px;color:#125e64}a{color:#076e83}img{width:100%;height:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:12px 10px;border-bottom:1px solid #dde4e9;text-align:left;vertical-align:top}th{background:#edf3f5}p,li{max-width:1050px}.muted{color:#526176}.stats{display:flex;gap:24px;flex-wrap:wrap}.stat{border-left:4px solid #147879;padding:10px 18px}.stat b{display:block;font-size:28px}.note{background:#fff5e7;padding:16px;border-left:4px solid #c96a35}input{font:inherit;padding:10px;width:min(600px,90%);border:1px solid #9cadb9;border-radius:4px}details{font-size:13px}summary{cursor:pointer}code{font-size:13px;overflow-wrap:anywhere}.small{font-size:13px}.scroll{overflow-x:auto}@media print{input,.no-print{display:none}body{margin:0;max-width:none}h2{break-after:avoid}tr{break-inside:avoid}}'''
    source_rows=[]
    for s in sources:
        tid=', '.join(s['task_ids'])
        role={'task_reference':'Task reference','identity_or_terms':'Identity / terms','service_destination':'Service destination'}
        details=f'<details><summary>{s["linked_task_count"]} linked task(s)</summary><code>{esc(tid)}</code><p>Recorded in: '+', '.join(f'<code>{esc(v)}</code>' for v in s['evidence_files'])+'</p></details>'
        source_rows.append(f'<tr><td>{s["source_id"]}</td><td>{esc(s["provider"])}</td><td><a href="{esc(s["url"])}">{esc(s["title"])}</a><div class="small muted">{esc(urlsplit(s["url"]).netloc)}</div></td><td>{esc("; ".join(role[r] for r in s["roles"]))}</td><td>{details}</td></tr>')
    source_table='<div class="scroll"><table id="sources-table"><thead><tr><th>ID</th><th>Provider</th><th>Source page</th><th>Role</th><th>Task mapping</th></tr></thead><tbody>'+''.join(source_rows)+'</tbody></table></div>'
    n=stats['source_urls']
    source_intro=f'''<p>{n['total']} distinct recorded external URLs: <b>{n['task_reference']} task references</b>, {n['identity_or_terms']} institution/terms pages and {n['service_destination']} service destination. {stats['tasks_with_external_references']} tasks have external references. COM-TA-001-ar uses an entirely fictional store policy.</p>
    <p>These are the sources actually linked to the samples, not every resource considered during research. The detailed JSON preserves source limitations and synthetic additions. URLs were inventoried from saved provenance; current web availability was not rechecked. URL counts preserve language versions, path-case variants and versioned endpoints.</p>
    <p><a href="sources.csv">Download source table (CSV)</a> · <a href="source_inventory.json">Detailed source notes (JSON)</a> · <a href="source_task_links.csv">Source-to-task evidence (CSV)</a></p>
    <label for="source-search">Filter by provider, title or task ID</label><p><input id="source-search" type="search" placeholder="For example: Stripe, Iraq, ISL-GI-049-ar" aria-controls="sources-table"></p><p class="small" id="source-count">{len(sources)} sources shown</p>'''
    script='''<script>const search=document.getElementById('source-search');const rows=[...document.querySelectorAll('#sources-table tbody tr')];search.addEventListener('input',()=>{const q=search.value.toLowerCase();let n=0;rows.forEach(r=>{const show=r.textContent.toLowerCase().includes(q);r.hidden=!show;if(show)n++});document.getElementById('source-count').textContent=n+' sources shown'});</script>'''
    design=[]
    for line in (ROOT/'docs/benchmark_basis.md').read_text().splitlines():
        if not line.startswith('| **'):continue
        cells=line.split('|');name=re.search(r'\*\*(.*?)\*\*',cells[1]).group(1)
        urls=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',cells[1])
        design.append('<li><b>'+esc(name)+'</b>: '+', '.join(f'<a href="{esc(u)}">{esc(l)}</a>' for l,u in urls)+'</li>')
    assert len(design)==10
    design_html='<h2>Methodological references: the ten benchmark designs</h2><p>These informed the structure, interaction model and evaluation approach. They are separate from the 93 task-reference URLs above; the inventory does not claim their task samples were copied.</p><ol>'+''.join(design)+'</ol>'
    gaps=stats['metadata_findings']['transaction_tasks_without_stateful_tag']
    findings=f'''<div class="note"><b>Interpretation and remaining work</b><ul>
    <li>Abilities and task types are overlapping author-assigned tags. They do not demonstrate model proficiency or equal task difficulty.</li>
    <li>Correction is tagged on {stats['abilities']['correction']} tasks; recovery on {stats['abilities']['recovery']}. These have substantially lower coverage than the core abilities.</li>
    <li>{len(gaps)} transactional-action tasks lack the stateful-transaction tag. This is a metadata review issue; approved task files were not edited. IDs: <code>{esc(', '.join(gaps))}</code>.</li>
    <li>No task is tagged single-call/no-call. Mathematical-execution labels do not count every task involving arithmetic.</li>
    <li>All 200 base requests are MSA, with English tool descriptions. Dialect variants are not additional base tasks; completed robustness runs are not inferred.</li>
    <li>All 200 received owner content approval. Only the original 10 are active in the runner; integration and execution validation of the other 190 remain pending.</li>
    <li>Human content review, independent expert review, source reuse permission and evaluated model success are distinct.</li></ul></div>'''
    overview=f'''<p class="muted">Repository inventory · {DATE} · unique base task IDs</p><h1>Sarj: the 200-task dataset</h1>
    <div class="stats"><div class="stat"><b>200</b>Authored and content-reviewed</div><div class="stat"><b>100 + 100</b>Islamic + commercial</div><div class="stat"><b>50 / 50</b>Inquiry / action in each domain</div><div class="stat"><b>10</b>Active pilot tasks</div></div>
    <p><a href="tasks.csv">Task inventory (CSV)</a> · <a href="statistics.json">Counts (JSON)</a> · <a href="sources.html">Complete source list</a></p>
    <h2>Domains, tracks and geography</h2><img src="figures/01_domains_tracks_countries.png" alt="Equal domain and track distribution; country counts for nine named countries and one unspecified fictional store.">
    <h2>Abilities and task types</h2><p>Each task may carry several tags. Counts therefore do not sum to 200. Zero-count taxonomy categories are retained.</p><img src="figures/02_abilities_and_types.png" alt="Declared ability and task-type coverage by domain.">
    <h2>Tool availability and source concentration</h2><img src="figures/03_tools_and_sources.png" alt="Distribution of available tools and ten most frequently cited source providers.">
    {findings}<h2>How this inventory was built</h2><p>The ten live pilot profiles were combined with the manifests for B02–B20. Frozen experimental copies and language variants were excluded. Approval was checked against the pilot review ledger and versioned batch approval records. Country labels were normalized from the scenario jurisdiction; the USD fictional-store pilot was left unspecified. Tools are those exposed in each task’s allowed-tools list, or its complete tool-contract file when that optional list is absent, matching the runtime. Sources were traced through source notes, selected batch source indices, task provenance and embedded environment links. No task code, simulator, evaluator, model or network request was executed.</p><p>See <a href="input_manifest.json">input hashes</a> for reproducibility. Raw source details, including failed-access notes and limits of real-service attribution, are retained in <a href="source_inventory.json">the source inventory</a>.</p>'''
    footer='<p class="muted small">Generated from the local Sarj repository. Figures show dataset composition, not benchmark scores.</p>'
    doc=lambda title,body:'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+style+'</style></head><body>'+body+script+'</body></html>'
    (OUT/'report.html').write_text(doc('Sarj 200-task inventory',overview+'<h2 id="sources">Complete recorded source list</h2>'+source_intro+source_table+design_html+footer),encoding='utf-8')
    (OUT/'sources.html').write_text(doc('Sarj complete source list','<h1>Sources used for the 200 Sarj samples</h1><p><a href="report.html">Back to figures and analysis</a></p>'+source_intro+source_table+design_html+footer),encoding='utf-8')

if __name__=='__main__':main()
