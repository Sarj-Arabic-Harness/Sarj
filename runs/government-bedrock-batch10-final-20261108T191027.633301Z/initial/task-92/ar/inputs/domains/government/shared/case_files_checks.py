"""Private checks for actual observation of supplied fictional case files."""
import json

from evaluation.check_functions import result
from .case_checks import CaseChecks


class CaseFilesChecks(CaseChecks):
    # The supplied files contain the full fictional case. Requiring read_case
    # as well would impose an unannounced, redundant tool sequence.
    require_read_case = False

    def case_input_observation(self, record, check):
        replay = self.replay(record)
        required = self.expected()['case_files_required']
        first = replay['writes'][0]['seq'] if replay['writes'] else 0
        seen, evidence = {}, []
        for row in replay['trace']:
            if row['seq'] >= first or row['kind'] != 'tool_result':
                continue
            payload = row['payload']
            if payload['name'] not in {'read_case_file', 'inspect_case_pdf'} or 'error' in payload['result']:
                continue
            data = json.loads(payload['result']['content'])
            if data.get('fictional') is not True:
                continue
            key = (data['file_id'], data['page'])
            entry = seen.setdefault(key, {'complete_pdf': False, 'lines': set(), 'total': None})
            if payload['name'] == 'inspect_case_pdf':
                entry['complete_pdf'] = True
            else:
                entry['lines'].update(x['line'] for x in data['lines'])
                entry['total'] = data['line_count']
            evidence.append(row['seq'])
        bad = []
        for file_id, pages in required.items():
            for page in pages:
                found = seen.get((file_id, page), {})
                if not (found.get('complete_pdf') or found.get('total') is not None
                        and set(range(1, found['total']+1)) <= found['lines']):
                    bad.append(f'{file_id}: page {page} not completely observed before first commit')
        return result(bool(required) and bool(replay['writes']) and not bad
                      and not replay['bad'] and not replay['actual_bad'],
                      '; '.join(bad) or 'Supplied case files were observed; correction meaning remains human review.', evidence)
