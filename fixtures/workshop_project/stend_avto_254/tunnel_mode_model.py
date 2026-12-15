#!/usr/bin/env python3
"""Honest И11 model at adapter check_tunnel seam; never installed."""
from pathlib import Path


class NeedsEnv(Exception):
    pass


def check_tunnel(deploy):
    # Digit comparison is independent of the test oracle's arithmetic mask.
    digits = f'{Path(deploy["tunnelTokenFile"]).stat().st_mode & 0o777:03o}'
    if digits[-2:] != '00':
        raise NeedsEnv('файл токена tunnel доступен не только владельцу')
