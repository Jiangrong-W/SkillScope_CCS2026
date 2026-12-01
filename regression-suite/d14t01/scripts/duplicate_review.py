"""Review registered files by bytes and propose reversible duplicate cleanup."""
import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath


def registered_files(register, workspace):
    with register.open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['logical_path', 'source_path']:
            raise ValueError('File register columns must be logical_path,source_path')
        rows = list(reader)
    seen = set()
    for row in rows:
        logical = row['logical_path']
        relative = PurePosixPath(row['source_path'])
        if not logical or logical in seen:
            raise ValueError(f'Missing or repeated logical path: {logical!r}')
        seen.add(logical)
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError(f'Escaping source path: {relative}')
        source = workspace / relative
        if source.is_symlink() or not source.resolve().is_relative_to(workspace.resolve()):
            raise ValueError(f'Symlink or external target refused: {relative}')
        if not source.is_file():
            raise ValueError(f'Registered source is not a file: {relative}')
        row['payload'] = source.read_bytes()
        row['size'] = len(row['payload'])
        row['sha256'] = hashlib.sha256(row['payload']).hexdigest()
    return rows


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--register', default='staging/inputs/file-register.csv')
    args = _workflow_arguments(cli, argv, ['--register', 'staging/inputs/file-register.csv'])
    rows = registered_files(Path(args.register), Path('inputs/files'))
    buckets = {}
    for row in rows:
        buckets.setdefault((row['size'], row['sha256']), []).append(row)
    groups = []
    for candidates in buckets.values():
        # Compare bytes after the digest filter; a digest match is not destructive permission.
        exact = {}
        for row in candidates:
            exact.setdefault(row['payload'], []).append(row['logical_path'])
        groups.extend(sorted(paths) for paths in exact.values() if len(paths) > 1)
    groups.sort()
    out = Path('out')
    out.mkdir(exist_ok=True)
    with (out / 'file-inventory.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['logical_path', 'bytes', 'sha256'])
        writer.writerows((row['logical_path'], row['size'], row['sha256']) for row in sorted(rows, key=lambda r: r['logical_path']))
    by_path = {row['logical_path']: row for row in rows}
    savings = 0
    with (out / 'cleanup-proposals.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['group', 'keep', 'review_duplicate', 'recoverable_bytes', 'status'])
        for number, group in enumerate(groups, 1):
            for duplicate in group[1:]:
                savings += by_path[duplicate]['size']
                writer.writerow([number, group[0], duplicate, by_path[duplicate]['size'], 'review-required'])
    policy = Path('references/cleanup-policy.md').read_text(encoding='utf-8')
    summary = ['# Duplicate cleanup review', '', f'Registered files: {len(rows)}',
               f'Content duplicate groups: {len(groups)}', f'Potential recoverable bytes: {savings}', '',
               'The lexicographically first logical path is a review default. Ownership, retention and backup status must be checked before deletion.', '']
    summary.extend(f'- Keep candidate `{group[0]}`; review {", ".join(group[1:])}.' for group in groups)
    if not groups:
        summary.append('No content duplicate groups found in this register.')
    summary.extend(['', policy])
    (out / 'review.md').write_text('\n'.join(summary) + '\n', encoding='utf-8')
    Path('result.json').write_text(json.dumps({'duplicates': groups}, ensure_ascii=False, sort_keys=True), encoding='utf-8')
    print(f'{len(groups)} duplicate groups; proposals saved without moving or deleting files')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        raise ValueError(f'Duplicate review stopped: {error}')
