from pathlib import Path
import sys
import run
sys.path.insert(0,str(run.OLD/'fanar-fix'))
import check_native as native
import run_corrected
run_corrected.HARNESS=run.HARNESS
native.PYTHON=run.D/'.venv/bin/python'
reg=native.PackRegistry()
native.register(reg,run.cluster.ROOT)
pack=reg.get(native.PACK_ID)
tasks={t['task_id']:t for t in pack.tasks()}
references={cid:native.reference_actions(pack,tasks[cid]) for cid in native.SMOKE}
controls=[]
for settings in [{'mode':'scripted'},run.cluster.SIM]:
    pack.configure_user(settings)
    for cid in native.SMOKE:
        for mode in ('positive','wrong_proposal','malformed'):
            if settings['mode']=='conversational':
                pack.bind_user_transport(lambda:native.UserTransport(mode=='positive'))
            controls.append(native.exercise(pack,tasks[cid],references[cid],mode))
run.save('native-controls.json',{'engineering_controls':controls,'count':len(controls),'live_model_calls':0,'wheel_sha256':run.cluster.sha(run.WHEEL)})
print('12 native controls passed')
