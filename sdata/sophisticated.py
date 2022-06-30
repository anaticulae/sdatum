# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================
"""\
Regression
==========

Do not fail on very long publisher, cause there is no data of this
amout of length in database.

>>> rate_publisher('YFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFFII'
... 'FIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFIFI')
0.0

"""

import difflib
import functools

import utila

import sdata
import sdata.check

MAXSIZE = 1024 * 1024


@functools.lru_cache(maxsize=MAXSIZE)
def rate_name(name: str, length_min=4) -> float:
    """\
    >>> rate_name('D’Andrea')
    1.0
    >>> rate_name('Klosterfelde')
    0.0
    >>> rate_name('KonRad')
    1.0
    >>> rate_name('Der')
    0.0
    >>> rate_name('Der Die Das')
    0.0
    >>> rate_name('Helmut Konrad')
    1.0
    """
    name = name.strip()
    if len(name) < length_min:
        return 0.0
    if ' ' in name:
        for item in name.split():
            if returnvalue := rate_name(item):
                return returnvalue
        return 0.0
    return rateme(name, varnames=('firstname', 'lastname'), nmax=4)


@functools.lru_cache(maxsize=MAXSIZE)
def rate_institution(name: str) -> float:
    """\
    >>> rate_institution('Technische Universitat Berlin')
    1.0
    >>> rate_institution(' HUMOBLDT-    NUIVERSITAET ZU BERLIN')
    1.0
    >>> rate_institution('RADBOUD UNIVERSITEIT NIJMEGEN')
    1.0
    """
    return rateme(name, varnames='institution', cutoff=0.75)


@functools.lru_cache(maxsize=MAXSIZE)
def rate_publisher(name: str) -> float:
    """\
    >>> rate_publisher('BRILL ACADEMIC')
    1.0
    """
    return rateme(name, varnames='publisher', cutoff=0.65)


@functools.lru_cache(maxsize=MAXSIZE)
def rate_city(name: str) -> float:
    """\
    >>> rate_city('Washington')
    1.0
    """
    return rateme(name, varnames='city')


def rateme(value: str, varnames: str, nmax: int = 1, cutoff: float = 0.85):
    value = sdata.check.normalize(value, umlaute=True)
    value = utila.normalize_whitespaces(value)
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
        cutoff=cutoff,
    )
    rate = len(matched) / nmax
    rate = utila.roundme(rate)
    return rate
