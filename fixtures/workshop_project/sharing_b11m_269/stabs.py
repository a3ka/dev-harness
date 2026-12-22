"""Named mutant routing, with live control and an unaffected honest neighbor."""
import json

import cases
import reference as ref


def run(execute):
    baseline = ref.blob(ref.BATTERY)
    control = ref.model(baseline)
    failures = 0
    for stub, name, neighbor in cases.LINKS:
        bad = ref.model(baseline, stub)
        red, detail = execute(bad, name, ref.ROOT, 1)
        good, _ = execute(control, name, ref.ROOT, 1)
        nearby, _ = execute(bad, neighbor, ref.ROOT, 1)
        caught = not red and good and nearby
        failures += not caught
        print(stub, 'NAMED_RED=' + str(not red), 'CONTROL=' + str(good),
              'HONEST_NEIGHBOR=' + str(nearby), json.dumps(detail, ensure_ascii=False), flush=True)
    print('STABS', len(cases.LINKS), 'ZHIVYH', failures, flush=True)
    return int(bool(failures))
