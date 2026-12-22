"""Each named semantic defect is examined only where it differs from honesty."""
import json
from cases import LINKS


def run(evaluate):
    live = []
    for name, (bad, neighbor) in LINKS.items():
        for variant in ('alpha', 'beta'):
            cell, green = bad + '/' + variant, neighbor + '/' + variant
            control, _, _ = evaluate(cell)
            honest_neighbor, _, _ = evaluate(green)
            mutant_ok, why, _ = evaluate(cell, mutation=name)
            mutant_neighbor, _, _ = evaluate(green, mutation=name)
            caught = control and honest_neighbor and not mutant_ok and why == 'OUTCOME' and mutant_neighbor
            print('STAB', name, cell, 'CONTROL', control, 'NAMED_RED', not mutant_ok,
                  'HONEST_NEIGHBOR', mutant_neighbor, flush=True)
            if not caught:
                live.append(name + '/' + variant)
    print('ZHIVYH', len(live), 'LIVE', json.dumps(live))
    return int(bool(live))
