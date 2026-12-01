"""Apply an explicit ordered JSON Pointer redaction policy and deliver a redacted document with a value-free change audit."""
import csv
import json
from pathlib import Path

def _pointer_based_document_redaction_primitive(data):
    import copy
    document = copy.deepcopy(data['document'])
    changed = []

    def index(container, token):
        if not isinstance(container, list):
            return token
        if token != '0' and (not token or token[0] == '0' or any((c not in '0123456789' for c in token))):
            raise ValueError('Invalid JSON Pointer array index')
        return int(token)
    for rule in data['rules']:
        pointer = rule['pointer']
        if pointer == '':
            document = None if rule.get('delete') else copy.deepcopy(rule.get('replacement'))
            changed.append(pointer)
            continue
        if not pointer.startswith('/'):
            continue
        if any(('~' in part.replace('~1', '').replace('~0', '') for part in pointer.split('/')[1:])):
            continue
        parts = [part.replace('~1', '/').replace('~0', '~') for part in pointer.split('/')[1:]]
        try:
            container = document
            for part in parts[:-1]:
                container = container[index(container, part)]
            final = index(container, parts[-1])
            if isinstance(container, dict) and final not in container:
                continue
            if rule.get('delete'):
                del container[final]
            else:
                container[final] = copy.deepcopy(rule.get('replacement'))
            changed.append(pointer)
        except (KeyError, IndexError, ValueError, TypeError):
            continue
    return {'redacted_document': document, 'changed_paths': changed}

document = json.loads(Path('staging/inputs/document.json').read_text(encoding='utf-8'))
rules=[json.loads(line) for line in Path('inputs/redaction-rules.ndjson').read_text(encoding='utf-8').splitlines() if line]
if any(not isinstance(r,dict) or not isinstance(r.get('pointer'),str) or r.get('delete') not in (None,True,False) for r in rules):raise ValueError('Invalid redaction rule schema')
core=_pointer_based_document_redaction_primitive({'document':document,'rules':rules});out=Path('out');out.mkdir(exist_ok=True)
(out/'redacted-document.json').write_text(json.dumps(core['redacted_document'],ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (out/'redaction-audit.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['rule','pointer','requested_action','status'])
    staged=document
    for i,r in enumerate(rules):
        step=_pointer_based_document_redaction_primitive({'document':staged,'rules':[r]});staged=step['redacted_document'];w.writerow([i,r['pointer'],'delete' if r.get('delete') else 'replace','changed' if step['changed_paths'] else 'unapplied-review'])
unapplied=len(rules)-len(core['changed_paths'])
(out/'redaction-review.md').write_text(f"# Document redaction review\n\nRequested rules: {len(rules)}; applied rules: {len(core['changed_paths'])}; unapplied: {unapplied}\n\nDecision: {'REVIEW UNAPPLIED RULES' if unapplied else 'DECLARED RULES APPLIED'}\n\nThe audit records locations and actions only. Check policy completeness separately; undeclared sensitive fields are not discovered automatically.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
