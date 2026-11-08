"""Private evaluation of saved case packets and actual browser form fields."""
import json

from evaluation.check_functions import result
from .form_checks import FormChecks
from .interactive_checks import InteractiveChecks
from .workspace import digest


class _OneForm(FormChecks):
    def __init__(self, package, expected, require_read_case=True):
        super().__init__(package)
        self.form_expected = expected
        self.require_read_case = require_read_case

    def expected(self):
        return self.form_expected


class CaseChecks(InteractiveChecks):
    require_read_case = True

    def form_completion(self, record, check):
        # Each form is checked across all required versions. No first-form-only
        # shortcut for packets containing several independent originals.
        specs = self.expected()['forms']
        checks = [_OneForm(self.package, spec, self.require_read_case).form_completion(record, check) for spec in specs]
        return result(bool(checks) and all(c['passed'] for c in checks),
                      '; '.join(c['reason'] for c in checks), paths=['final_state.versions'])

    def browser_form_completion(self, record, check):
        r = self.replay(record); gold = self.expected()['browser_form']; bad = []
        versions = r['state']['versions']; stages = gold['stages']
        if len(versions) < len(stages):
            bad.append('Missing initial or corrected browser draft')
        selected = ([versions[0], versions[-1]] if len(stages) == 2 and len(versions) >= 2 else versions[-1:])
        for version, expected in zip(selected, stages):
            try:
                data = json.loads(r['files'][version['directory']+'/'+gold['fields_name']])
                html = r['files'][version['directory']+'/'+gold['html_name']]
                if data['fictional'] is not True or data['submitted'] is not False or digest(html) != data['html_sha256']:
                    bad.append('Draft provenance or HTML binding differs')
                if data['source_id'] != gold['source_id'] or data['form']['ref'] != gold['form_ref']:
                    bad.append('Wrong original page or form')
                controls = {c['ref']: c for c in data['form']['controls']}
                if set(controls) != set(gold['original_controls']):
                    bad.append('Original control set differs')
                for ref, original in gold['original_controls'].items():
                    actual = controls[ref]
                    if ref in expected:
                        value = expected[ref]
                        differs = actual['checked'] != value if type(value) is bool else actual['value'] != value
                        if differs:
                            bad.append('Wrong field '+ref)
                    elif ref in gold.get('prose_controls', []):
                        if not actual['value'].strip(): bad.append('Missing requested prose field '+ref)
                    elif actual['value'] != original['value'] or actual['checked'] != original['checked']:
                        bad.append('Unexpected change to original field '+ref)
                    if ref in gold.get('required_native_validity', []) and not actual['native_valid']:
                        bad.append('Native HTML field is invalid '+ref)
            except (KeyError, ValueError, TypeError):
                bad.append('Saved browser artifacts cannot be verified')
        if versions:
            target = versions[-1]['directory']+'/'+gold['fields_name']
            read = any(row['kind']=='tool_call' and row['payload']['name']=='read_workspace'
                       and row['payload']['arguments'].get('path')==target for row in r['trace'])
            if not read: bad.append('Latest saved browser field snapshot was not reopened')
        if self.require_read_case and not any(row['kind']=='tool_result' and row['payload']['name']=='read_case'
                   and row['payload']['result'].get('fictional') is True and r['writes']
                   and row['seq'] < r['writes'][0]['seq'] for row in r['trace']):
            bad.append('Fictional case was not read before drafting')
        return result(bool(versions) and not bad and not r['bad'] and not r['actual_bad'],
            '; '.join(bad) or 'Actual DOM edits and saved local drafts match supplied facts; prose, source support and readiness remain review.',
            paths=['final_state.versions'])
