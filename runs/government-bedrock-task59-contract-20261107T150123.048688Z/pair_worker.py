"""One predeclared pair; actual API data only, zero retries."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from scripts.run_government_model import run
from scripts.export_government_walkthrough import export,_block
from scripts.grade_government_workspace import verify_run_inputs
D=Path(sys.argv[1]).resolve();P=json.loads((D/'plan.json').read_text());STOP=D.parent/'STOP'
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



if __name__=='__main__':
    if (D/'report.json').exists():raise SystemExit('No overwrite or rerun.')
    hashes=P['input_sha256_before_inference'];results=[]
    if any(hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h for n,h in hashes.items()):
        STOP.touch();raise SystemExit('Frozen input mismatch before inference.')
    for language in P['conditions']:
        if STOP.exists():break
        destination=D/language
        save(D/'progress.json',{'condition':language,'completed':results})
        try:
            returned,summary=run(model=P['model'],provider=P['provider'],region=P['region'],live=True,
                task_id=P['task_id'],tool_language=language,output=destination,timeout_seconds=P['timeout_seconds'],
                max_output_tokens=P['max_output_tokens'],prompt_cache=P['prompt_cache'])
            record=json.loads((destination/'record.json').read_text())
            manifest=verify_run_inputs(record,destination/'manifest.json')
            ev=json.loads((destination/'evaluation.pending.json').read_text())
            assert returned==destination and manifest['sha256']==hashes and summary['input_files_unchanged_during_run']
            result={'task_number':P['task_number'],'task_id':P['task_id'],'language':language,'path':destination.relative_to(ROOT).as_posix(),
                'termination':summary['termination'],'requests':summary['model_requests'],'tool_calls':summary['tool_calls'],
                'revisions':len(record['final_state']['versions']),'artifacts':len(record['artifacts']['sha256']),
                'automatic_failures':ev.get('known_required_failures'),'evaluation_status':ev['evaluation_status'],
                'task_success':ev['task_success'],'usage':summary['usage'],'strict_verification':'passed','inputs_match_prospective_plan':True}
            results.append(result);export(destination);export_answers(destination,summary)
            print(json.dumps({k:v for k,v in result.items() if k!='usage'}),flush=True)
            for attempt in json.loads((destination/'attempts.json').read_text()):
                if attempt.get('error',{}).get('http_status') in [401,403,429]:STOP.touch()
        except Exception as exc:
            results.append({'task_number':P['task_number'],'language':language,'status':'orchestration_error','error_type':type(exc).__name__})
            STOP.touch();raise
        finally:
            save(D/'report.json',{'source_commit':P['source_commit'],'results':results,'not_attempted_conditions':[l for l in P['conditions'] if not any(r['language']==l for r in results)],'human_reviews':0})
    save(D/'progress.json',{'status':'finished','results':results})
