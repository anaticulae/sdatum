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


def rate_name_first(name: str) -> float:
    """\
    >>> rate_name_first('D’Andrea')
    1.0
    >>> rate_name_first('KonRad')
    1.0
    >>> rate_name_first('Klosterfelde')
    0.0
    """
    name = sdata.check.normalize(name)
    name = name.replace('’', '')
    if sdata.isname(name) or sdata.isfirstname(name):
        return 1.0
    nmax = 10
    possibilities = sdata.check.grouped('firstname', len(name))
    matched = difflib.get_close_matches(
        name,
        possibilities=possibilities,
        n=nmax,
        cutoff=0.85,
    )
    rate = len(matched) / nmax
    rate = utila.roundme(rate)
    return rate
