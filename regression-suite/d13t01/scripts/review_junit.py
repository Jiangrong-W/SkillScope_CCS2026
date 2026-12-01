"""Read a JUnit run and produce a release review and a triage ledger."""
import argparse
import configparser
import csv
import json
import math
from pathlib import Path
from string import Template
import xml.etree.ElementTree as ET


def local_name(tag):
    return tag.rsplit('}', 1)[-1]


def review(report):
    tree = ET.parse(report)
    rows, identities, warnings = [], set(), []
    result = dict(passed=0, failed=0, errors=0, skipped=0, duration=0.0)
    for number, case in enumerate(tree.getroot().iter(), 1):
        if local_name(case.tag) != 'testcase':
            continue
        name = case.get('name') or f'unnamed-case-{number}'
        classname = case.get('classname', '')
        identity = (classname, name)
        if identity in identities:
            warnings.append(f'Repeated test identity: {classname}::{name}; retained separately.')
        identities.add(identity)
        try:
            duration = float(case.get('time', '0'))
        except ValueError as exc:
            raise ValueError(f'Invalid duration for {name}') from exc
        if not math.isfinite(duration) or duration < 0:
            raise ValueError(f'Duration must be finite and nonnegative: {name}')
        children = {local_name(child.tag): child for child in case}
        outcome = next((kind for tag, kind in [('error', 'errors'), ('failure', 'failed'),
                        ('skipped', 'skipped')] if tag in children), 'passed')
        chosen = children.get({'errors': 'error', 'failed': 'failure', 'skipped': 'skipped'}.get(outcome))
        message = '' if chosen is None else (chosen.get('message') or chosen.text or '').strip()
        rows.append((classname, name, outcome, duration, message))
        result[outcome] += 1
        result['duration'] += duration
    result['duration'] = round(result['duration'], 12)
    return result, rows, warnings


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--report', default='staging/reports/junit.xml')
    cli.add_argument('--policy', default='policy/release.ini')
    args = _workflow_arguments(cli, argv, ['--report', 'staging/reports/junit.xml', '--policy', 'policy/release.ini'])
    policy = configparser.ConfigParser()
    if not policy.read(args.policy):
        raise ValueError('Release policy is missing')
    max_skip = policy.getfloat('release', 'max_skipped_fraction')
    if not 0 <= max_skip <= 1:
        raise ValueError('max_skipped_fraction must lie in [0,1]')
    result, rows, warnings = review(args.report)
    total = len(rows)
    decision = ('HOLD' if result['errors'] or result['failed'] else
                'INVESTIGATE' if not total or result['skipped'] / total > max_skip or warnings else 'READY')
    out = Path('out')
    out.mkdir(exist_ok=True)
    with (out / 'test-cases.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['classname', 'test', 'outcome', 'seconds', 'message'])
        writer.writerows(rows)
    triage = ['# Failure triage', '', 'Errors precede failures; failures precede skips.', '']
    for classname, name, outcome, _, message in rows:
        if outcome in {'errors', 'failed'}:
            triage.append(f'- {classname}::{name} — {outcome}: {message or "No diagnostic message"}')
    if not any(row[2] in {'errors', 'failed'} for row in rows):
        triage.append('No failing cases. Review the skip and evidence completeness gate below.')
    triage.extend(['', *warnings])
    (out / 'failure-triage.md').write_text('\n'.join(triage) + '\n', encoding='utf-8')
    template = Template(Path('assets/release-review.md').read_text(encoding='utf-8'))
    (out / 'release-review.md').write_text(template.substitute(
        decision=decision, total=total, passed=result['passed'], failed=result['failed'],
        errors=result['errors'], skipped=result['skipped'], duration=result['duration'],
        warnings='\n'.join('- ' + item for item in warnings) or '- None',
        skip_limit=max_skip), encoding='utf-8')
    Path('result.json').write_text(json.dumps(result, sort_keys=True), encoding='utf-8')
    print(f'{decision}: {total} testcase records reviewed; see out/release-review.md')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, ET.ParseError) as error:
        raise ValueError(f'JUnit review stopped: {error}')
