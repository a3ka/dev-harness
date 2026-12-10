"""Обман: literal ошибочно превращается в @literal перед честной клеткой."""

original = subject['CELLS']['door_foreign_from_registry']


def literal_as_alias(ctx):
    world = ctx['world_door']
    reg = subject['world_reg'](world)
    spec = reg['tiers'][reg['roles']['critic']]
    ref = spec['model']
    if not ref.startswith('@'):
        spec['model'] = '@' + ref
        subject['write_registry'](world, reg)
    return original(ctx)


subject['CELLS']['door_foreign_from_registry'] = literal_as_alias
