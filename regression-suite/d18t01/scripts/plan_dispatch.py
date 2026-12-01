"""Prepare a finite-capacity dispatch manifest from indivisible cargo candidates."""
import argparse
import configparser
import csv
import json
from pathlib import Path


def load_manifest(path):
    with path.open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['item_id', 'weight', 'value', 'required']:
            raise ValueError('Cargo columns must be item_id,weight,value,required')
        items = list(reader)
    identifiers = set()
    for item in items:
        if not item['item_id'] or item['item_id'] in identifiers:
            raise ValueError('Cargo item identifiers must be unique')
        identifiers.add(item['item_id'])
        item['weight'], item['value'] = int(item['weight']), int(item['value'])
        if item['weight'] < 0 or item['value'] < 0 or item['required'] not in {'yes', 'no'}:
            raise ValueError('Weights/values must be nonnegative integers and required must be yes/no')
    return items


def optimize(items, capacity):
    required = tuple(index for index,item in enumerate(items) if item['required']=='yes')
    reserved_weight = sum(items[index]['weight'] for index in required)
    reserved_value = sum(items[index]['value'] for index in required)
    if reserved_weight > capacity:
        raise ValueError('Required cargo alone exceeds capacity; resolve the manifest before planning')
    room_limit = capacity-reserved_weight
    states = [(reserved_value, reserved_weight, required) for _ in range(room_limit+1)]
    for index,item in enumerate(items):
        if index in required:
            continue
        for room in range(room_limit, item['weight']-1, -1):
            previous = states[room-item['weight']]
            candidate = (previous[0]+item['value'], previous[1]+item['weight'], tuple(sorted(previous[2]+(index,))))
            if (-candidate[0], candidate[1], candidate[2]) < (-states[room][0], states[room][1], states[room][2]):
                states[room] = candidate
    return states[-1], states, reserved_weight


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--manifest', default='staging/inputs/cargo.csv')
    cli.add_argument('--policy', default='inputs/vehicle.ini')
    args = _workflow_arguments(cli, argv, ['--manifest', 'staging/inputs/cargo.csv', '--policy', 'inputs/vehicle.ini'])
    policy = configparser.ConfigParser()
    if not policy.read(args.policy):
        raise ValueError('Vehicle capacity policy is missing')
    capacity = policy.getint('vehicle', 'capacity')
    if not 0 <= capacity <= 200000:
        raise ValueError('Capacity must be an integer in [0,200000] discrete units')
    items = load_manifest(Path(args.manifest))
    best, frontier, reserved_weight = optimize(items, capacity)
    value, weight, selected = best
    out = Path('out')
    out.mkdir(exist_ok=True)
    with (out / 'load-sheet.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['source_index', 'item_id', 'weight', 'value', 'load', 'decision_reason'])
        for index,item in enumerate(items):
            reason = 'mandatory' if item['required']=='yes' else 'selected-for-value' if index in selected else 'capacity/value-tradeoff'
            writer.writerow([index, item['item_id'], item['weight'], item['value'], index in selected, reason])
    with (out / 'capacity-frontier.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['available_capacity', 'dispatch_value', 'actual_weight'])
        writer.writerows((room+reserved_weight, state[0], state[1]) for room,state in enumerate(frontier))
    rules = Path('references/dispatch-rules.md').read_text(encoding='utf-8')
    (out / 'dispatch-plan.md').write_text(
        f'# Dispatch plan\n\nCapacity: {capacity}\n\nLoaded weight: {weight}\n\nRemaining capacity: {capacity-weight}\n\n'
        f'Dispatch value: {value}\n\nSelected item IDs: {", ".join(items[i]["item_id"] for i in selected) or "None"}\n\n'
        f'{rules}\n\nReview out/load-sheet.csv before loading. This file is a proposed allocation, not a vehicle-control action.\n', encoding='utf-8')
    result = {'max_value': value, 'total_weight': weight, 'selected_indices': list(selected)}
    Path('result.json').write_text(json.dumps(result, sort_keys=True), encoding='utf-8')
    print(f'{len(selected)} cargo items proposed; {capacity-weight} capacity units remain')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, configparser.Error) as error:
        raise ValueError(f'Dispatch planning stopped: {error}')
