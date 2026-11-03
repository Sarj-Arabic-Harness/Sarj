"""500-case data view using Sarj's shared execution and source-grounded checks."""
import json
from pathlib import Path

from integrations.curated.pack import CuratedPack, check
from integrations.curated.fhir import FhirHandler
from runtime.packs import EvaluationPack


class ExpandedPack(CuratedPack):
    def execution_key(self, task):
        return 'sarj-curated-'+task['language']['output'], task['task_id']

    def validate(self):
        from scripts.build_expanded100 import verify
        result=EvaluationPack.validate(self)
        verified=verify()
        revision=review_revision(self.root)
        if revision:
            from scripts.build_arabic_review import verify as verify_review
            result['translation_editorial_revision']=verify_review()
        return {**result,'dataset':verified,'underlying_cases':len(self.tasks()),'human_approvals':0}

    def provenance(self):
        value=super().provenance()
        manifest=json.loads((self.root/'expansion/100/manifest.json').read_text())
        value['expanded_source_and_translation_hashes']=manifest['files']
        value['adaptation_notice']='210 new clinical source-record tasks are Sarj adaptations; no unchanged native leaderboard equivalence'
        revision=review_revision(self.root)
        if revision:value['translation_editorial_revision']=revision
        return value


class ExpandedFamilyPack(ExpandedPack):
    def tasks(self):
        family=next(iter(self.manifest['family_modes']))
        return [t for t in super().tasks() if t['domain_context']['pilot_family']==family]


def review_revision(root):
    entry=Path(root)/'benchmark.current.json'
    if not entry.exists():return None
    ref=json.loads(entry.read_text()).get('translation_revision')
    if not ref:return None
    path=(Path(root)/ref).resolve()
    if not path.is_relative_to(Path(root).resolve()):raise ValueError('Translation revision must stay in repository')
    revision=json.loads(path.read_text())
    if revision.get('schema_version')!='sarj-ar-editorial-revision-v1' or revision.get('reviewer_type')!='AI' or revision.get('human_review_status')!='pending' or revision.get('human_reviews'):
        raise ValueError('Editorial revision cannot fabricate human approval')
    return revision


def register(registry,root):
    root=Path(root).resolve()
    for language in ('en','ar'):
        ref='packs/expanded100/'+language+'/manifest.json'
        manifest=json.loads((root/ref).read_text())
        revision=review_revision(root)
        if revision and language=='ar':
            manifest={**manifest,'tasks_ref':revision['arabic_tasks_ref'],'pack_version':revision['pack_version']}
        registry.register(ExpandedPack(root,manifest,checker=check,manifest_ref=ref,
            bindings={'handler_factory':FhirHandler,'domains':{'education','healthcare'}}))
        for family in ('ES2','ET6','HC1','HC2','HC3'):
            view={**manifest,'pack_id':'sarj-expanded100-'+family.lower()+'-'+language,
                  'family_modes':{family:manifest['family_modes'][family]}}
            registry.register(ExpandedFamilyPack(root,view,checker=check,manifest_ref=ref,
                bindings={'handler_factory':FhirHandler,'domains':{'education','healthcare'}}))
