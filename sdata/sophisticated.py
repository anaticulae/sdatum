# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import difflib

import utila

import sdata
import sdata.check


def rate_name(name: str) -> float:
    """\
    >>> rate_name('D’Andrea')
    1.0
    >>> rate_name('Klosterfelde')
    0.0
    >>> rate_name('KonRad')
    1.0
    """
    return rateme(name, varnames=('firstname', 'lastname'), nmax=4)


def rateme(value: str, varnames: str, nmax: int = 1):
    value = sdata.check.normalize(value)
    value = value.replace('’', '')
    # fast match first
    for varname in [varnames] if isinstance(varnames, str) else varnames:
        method = getattr(sdata, f'is{varname}')
        rate = method(value)
        if not rate:
            continue
        return 1.0
    if not isinstance(varnames, str):
        for varname in varnames:
            rate = rateme(value, varname)
            if not rate:
                continue
            rate = utila.roundme(rate)
            return rate
        return 0.0
    possibilities = sdata.check.grouped(varnames, len(value))
    matched = difflib.get_close_matches(
        value,
        possibilities=possibilities,
        n=nmax,
        cutoff=0.85,
    )
    rate = len(matched) / nmax
    rate = utila.roundme(rate)
    return rate
