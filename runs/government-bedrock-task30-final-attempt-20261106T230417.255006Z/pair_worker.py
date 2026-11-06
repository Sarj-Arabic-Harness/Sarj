"""One frozen pair in its own process; no hidden retries or reference input."""
from pathlib import Path
import hashlib,json,sys
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export,_block
from scripts.grade_government_workspace import verify_run_inputs
DIRECTORY=Path(sys.argv[1]).resolve()
PLAN=json.loads((DIRECTORY/'plan.json').read_text())
STOP=DIRECTORY.parent/'STOP'
def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def export_answers(directory, summary):
    responses = sorted((directory / 'api_calls').glob('*.response.json'))
    answer = None
    if summary['termination'] == 'final' and responses:
        response = json.loads(responses[-1].read_text())
        answer = '\n'.join(b['text'] for b in response['output']['message']['content'] if 'text' in b)
    text = answer if answer is not None else 'No accepted final answer; inspect the retained native responses and termination.'
    (directory / 'final_answer.md').write_text(text + '\n')
    lines = ['# Actual model answer and saved artifacts\n', text,
             '\nThese are actual run outputs, not the private reference answer. Human review is pending.\n']
    record = json.loads((directory / 'record.json').read_text())
    for relative in sorted(record.get('artifacts', {}).get('sha256', {})):
        path = directory / 'artifacts' / relative
        lines.append(f'## [{relative}](artifacts/{relative})\n')
        if path.suffix in {'.md', '.txt', '.json', '.csv'}:
            lines.append(_block(path.read_text(), 'text'))
        else:
            lines.append('Original binary artifact; use the link above.\n')
    (directory / 'answer_and_artifacts.md').write_text('\n'.join(lines))



def main():
    if (DIRECTORY/'report.json').exists():raise SystemExit('Never overwrite an existing pair.')
    hashes=PLAN['input_sha256_before_inference']
    if any(hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h for n,h in hashes.items()):
        STOP.touch();raise SystemExit('Frozen input mismatch before inference.')
    started=datetime.now(timezone.utc).isoformat();results=[]
    for language in PLAN['conditions']:
        if STOP.exists():break
        destination=DIRECTORY/language
        save(DIRECTORY/'progress.json',{'condition':language,'results':results})
        try:
            _,summary=run(model=PLAN['model'],provider='bedrock',region=PLAN['region'],live=True,
                task_id=PLAN['task_id'],tool_language=language,output=destination,
                timeout_seconds=PLAN['timeout_seconds'],max_output_tokens=PLAN['max_output_tokens'],prompt_cache=PLAN['prompt_cache'])
            record=json.loads((destination/'record.json').read_text())
            manifest=verify_run_inputs(record,destination/'manifest.json')
            evaluation=json.loads((destination/'evaluation.pending.json').read_text())
            assert manifest['sha256']==hashes and summary['input_files_unchanged_during_run']
            entry={'task_number':PLAN['task_number'],'language':language,'path':destination.relative_to(ROOT).as_posix(),
                'termination':summary['termination'],'requests':summary['model_requests'],'tool_calls':summary['tool_calls'],
                'revisions':len(record['final_state']['versions']),'artifacts':len(record['artifacts']['sha256']),
                'usage':summary['usage'],'evaluation_status':summary['evaluation_status'],'task_success':summary['task_success'],
                'automatic_failures':evaluation.get('known_required_failures'),'strict_verification':'passed',
                'inputs_match_prospective_plan':True,'inputs_unchanged':True}
            results.append(entry)
            export(destination);export_answers(destination,summary)
            print(json.dumps({k:v for k,v in entry.items() if k!='usage'}),flush=True)
            if entry['termination']=='infrastructure_error':
                last=json.loads((destination/'attempts.json').read_text())[-1]
                if last.get('error',{}).get('http_status')!=503:STOP.touch()
        except Exception as exc:
            results.append({'task_number':PLAN['task_number'],'language':language,'status':'orchestration_error','error_type':type(exc).__name__})
            STOP.touch();break
    save(DIRECTORY/'report.json',{'task_number':PLAN['task_number'],'source_commit':PLAN['source_commit'],
        'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'results':results,
        'not_attempted_conditions':[l for l in PLAN['conditions'] if not any(r['language']==l for r in results)],
        'human_reviews':0,'semantic_successes_claimed':0})
    save(DIRECTORY/'progress.json',{'status':'finished','results':results})
if __name__=='__main__':main()
