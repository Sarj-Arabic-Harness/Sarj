#!/usr/bin/env python3
"""Bind specific Codex AI adjudications to exact text; never human sign-off."""
import io,json,re,sys,tokenize
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.review_arabic_translations import DATA,write,sha,issues,numbers

SOURCE_ERROR_EVIDENCE={
 '88a0ede9c89ac5cc844a39ff':'The supplied student work itself says x = 1400/5 = 280 and mixes cents/dollars. Translation must retain it, not replace it with 14000. كسب now makes earnings explicit.',
 '8f78a9b01f8cda44c5cd206b':'The source explicitly contains 3 x 33 = 99 and 990 / 99 = 10. The checker inferred a corrected 90/11 solution from the problem. That would change the deliberately incorrect student work. Deck terminology and noun agreement are corrected separately.',
 'c15de2c9c15e4ad633428189':'English student work explicitly says Maxwell is 2 x 2 = 4, then 4-2 = 2. The checker substituted the mathematically correct 8; the translation correctly retains the source error.',
 '9b38f0b7cbacfa46ffd53882':'English student work explicitly says 16 x 21 = 336. The checker hallucinated 16 x 7 = 112 as the source. Both languages must retain 336.',
 '735582966c65621be68a7823':'The English student work explicitly uses 30 x 3 = 90, 30 x 2 = 60, 30 x 1 = 30 and totals 180. Correcting those to 10 sheets/folder would remove the tested error. Only Arabic grammar changed.',
 '006d3753347025f3256d4a70':'The supplied English student work itself says 30/2 = 15 days but calculates $20 x 30 = $600 for month three. This inconsistency is intentionally preserved.',
 'fbbbadfdea081bae3d75e263':'The supplied English work literally says 2l = 28, so l = 14. The checker falsely recalls 2l = 56. The Arabic preserves the actual source.',
 '6e3c74051ee0ec69c3a7b6a4':'The English student work itself doubles both purchases: 2 x $3.00 = $6.00 and 2 x $2.50 = $5.00, totalling $220. A corrected $110 result would change the source error.',
 '721a34449b1bd4ac7561cc43':'The source explicitly says afterward when he drinks 1 ounce of coffee because it is cold. Arabic retains this awkward temporal/causal source clause without inventing a new fact or repairing the student reasoning.',
 'f7874ceb768afd94a24c1e69':'The source deliberately contains q = 0.0004 in step 2. The checker itself acknowledges that Arabic reproduces it faithfully. Do not insert sqrt or a corrected allele frequency into the sample.',
}

def executable_tokens(code):
 return [(t.type,t.string) for t in tokenize.generate_tokens(io.StringIO(code).readline) if t.type!=tokenize.COMMENT]

def comment_only(source,target):
 src=re.findall(r'```[^\n]*\n([\s\S]*?)```',source);dst=re.findall(r'```[^\n]*\n([\s\S]*?)```',target)
 if len(src)!=len(dst):return False
 for a,b in zip(src,dst):
  if a==b:continue
  if executable_tokens(a)!=executable_tokens(b):return False
  sa=[t.string for t in tokenize.generate_tokens(io.StringIO(a).readline) if t.type==tokenize.COMMENT]
  sb=[t.string for t in tokenize.generate_tokens(io.StringIO(b).readline) if t.type==tokenize.COMMENT]
  if len(sa)!=len(sb) or any(numbers(x)!=numbers(y) for x,y in zip(sa,sb)):return False
 return True

def main():
 u=json.loads((DATA/'units.before.json').read_text())['units'];r=json.loads((DATA/'ai-review.json').read_text());a=json.loads((DATA/'fidelity-audit.json').read_text());adjudicated=0;resolved=0
 if r.get('preparation_locked_by_correction'):raise ValueError('Historical adjudication is superseded by versioned corrections; preserve the dated source comparisons.')
 for uid,v in r['units'].items():
  source=u[uid]['english'];after=v['arabic_after'];flags=issues(source,after);v['integrity_flags']=flags;resolutions=[]
  for flag in flags:
   if flag=='code_fence_difference' and comment_only(source,after):reason='Seven source Python comments were translated; Python tokenization excluding COMMENT is identical, and comment numeric values and all output/string literals are unchanged.'
   elif uid=='a2594eb3324576ce2c43c1af' and flag=='numeric_inventory_difference' and '50th' in source and 'الخمسين' in after:reason='The 50th percentile is المئين الخمسين. This is an equivalent ordinal rendering of 50, not a changed value.'
   elif uid=='68b2cde14ff93f84b689131c' and flag=='numeric_inventory_difference' and '2 whiteboards' in source and 'سبورتين بيضاوين' in after:reason='Two whiteboards is rendered with the Arabic dual سبورتين بيضاوين. The quantity two is preserved; no clinical value, identifier or API argument is involved.'
   elif flag=='missing_source_identifier:computer_science' and all(x['path']==['agent_input','context','persona'] for x in u[uid]['members']) and 'علوم الحاسوب' in after:reason='computer_science is a display subject label inside a natural-language teacher persona, not an API/key/record identifier. It is rendered علوم الحاسوب; executable identifiers and metadata stay unchanged. This lexical normalization is documented.'
   else:raise ValueError('Unresolved integrity flag '+uid+': '+flag)
   resolutions.append({'flag':flag,'reason':reason,'source_sha256':sha(source),'after_sha256':sha(after),'reviewer_type':'AI','reviewer':'Codex','human_review_status':'pending'});resolved+=1
  v['integrity_resolutions']=resolutions;v['admission_status']='AI_edited_pending_human_review'
  check=a['units'][uid];stale=check['arabic_sha256']!=sha(after)
  if stale:
   edges={}
   for change in v.get('editorial_overrides',[]):
    if change['reviewer_type']!='AI' or sha(change['arabic_before_override'])!=change['before_sha256'] or sha(change['arabic_after_override'])!=change['after_sha256']:raise ValueError('Invalid editorial override evidence')
    edges[change['before_sha256']]=change['after_sha256']
   cursor=check['arabic_sha256'];seen=set()
   while cursor in edges and cursor not in seen:
    seen.add(cursor);cursor=edges[cursor]
   if cursor!=sha(after):raise ValueError('Unlogged change since last AI fidelity audit: '+uid)
  if not check['faithful'] and uid not in SOURCE_ERROR_EVIDENCE:raise ValueError('AI semantic objection needs actual resolution: '+uid)
  if stale or not check['faithful']:
   # The old automated verdict remains visible. This is an explicitly attributed
   # AI editorial adjudication on the new exact text, never rewritten API output.
   reason=SOURCE_ERROR_EVIDENCE.get(uid,'The latest AI audit accepted the preceding source translation. The logged Codex edits only normalize Arabic number–noun agreement, earnings/deck wording or explicitly documented source notation; all numbers, code, student errors and grading requirements remain unchanged.')
   check['adjudication']={'reviewer_type':'AI','reviewer':'Codex (model ID not recorded)','decision':'faithful_to_source','source_sha256':sha(source),'after_sha256':sha(after),'prior_audit_arabic_sha256':check['arabic_sha256'],'reason':reason,'human_review_status':'pending'};adjudicated+=1
 r['review_models']=['gpt-4.1-mini-2025-04-14','Codex (model ID not recorded)'];write(DATA/'ai-review.json',r);write(DATA/'fidelity-audit.json',a)
 print(json.dumps({'AI_adjudications':adjudicated,'documented_integrity_equivalences':resolved,'human_approvals':0}))
if __name__=='__main__':main()
