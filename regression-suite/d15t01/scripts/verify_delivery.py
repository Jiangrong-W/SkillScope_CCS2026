"""Check an artifact against an offline SHA-256 inclusion proof and trust anchor."""
import argparse
import configparser
import csv
import hashlib
import json
from pathlib import Path
import re
from string import Template


def digest_bytes(value, label):
    if not re.fullmatch(r'[0-9a-fA-F]{64}', value):
        raise ValueError(f'{label} must be exactly a 32-byte hexadecimal digest')
    return bytes.fromhex(value)


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--artifact', default='staging/inputs/artifact.bin')
    cli.add_argument('--proof', default='inputs/inclusion-proof.csv')
    cli.add_argument('--anchor', default='inputs/trust-anchor.ini')
    args = _workflow_arguments(cli, argv, ['--artifact', 'staging/inputs/artifact.bin', '--proof', 'inputs/inclusion-proof.csv', '--anchor', 'inputs/trust-anchor.ini'])
    anchor = configparser.ConfigParser()
    if not anchor.read(args.anchor):
        raise ValueError('Trust anchor file is missing')
    trusted_root = digest_bytes(anchor.get('delivery', 'root'), 'Root')
    payload = Path(args.artifact).read_bytes()
    digest = hashlib.sha256(payload).digest()
    trace = [(0, 'leaf', '', digest.hex())]
    with Path(args.proof).open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['side', 'hash']:
            raise ValueError('Proof columns must be side,hash in leaf-to-root order')
        for depth, step in enumerate(reader, 1):
            if step['side'] not in {'left', 'right'}:
                raise ValueError(f'Unknown sibling direction at proof level {depth}')
            sibling = digest_bytes(step['hash'], f'Level {depth} sibling')
            digest = hashlib.sha256(sibling + digest if step['side'] == 'left' else digest + sibling).digest()
            trace.append((depth, step['side'], sibling.hex(), digest.hex()))
    valid = digest == trusted_root
    out = Path('out')
    out.mkdir(exist_ok=True)
    with (out / 'proof-trace.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['level', 'sibling_side', 'sibling_sha256', 'computed_sha256'])
        writer.writerows(trace)
    decision = 'ACCEPT' if valid else 'REJECT'
    (out / 'acceptance.txt').write_text(decision + '\n', encoding='utf-8')
    template = Template(Path('assets/receipt.md').read_text(encoding='utf-8'))
    (out / 'verification-receipt.md').write_text(template.substitute(
        decision=decision, artifact=args.artifact, size=len(payload), levels=len(trace)-1,
        root=trusted_root.hex(), computed=digest.hex()), encoding='utf-8')
    result = {'valid': valid, 'computed_root': digest.hex()}
    Path('result.json').write_text(json.dumps(result, sort_keys=True), encoding='utf-8')
    print(f'{decision}: inclusion proof checked; receipt records the supplied trust anchor')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, configparser.Error) as error:
        raise ValueError(f'Delivery verification stopped: {error}')
