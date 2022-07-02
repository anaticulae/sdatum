# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import collections
import functools

import utila

import sdata


def lookup(item):
    """\
    >>> lookup('eu')
    ['Europäisch Union', 'Basque language', 'Europium', 'Europa Island']
    >>> lookup('this is no abbrev') is None
    True
    """
    item = item.lower()
    data = loadit()
    try:
        return data[item]
    except KeyError:
        return None


@functools.lru_cache(maxsize=1)
def loadit() -> dict:
    group = collections.defaultdict(list)
    for fname in 'abbrev abbrev_ger abbrev_more'.split():
        path = utila.join(sdata.ROOT, f'sdata/dicts/{fname}.dict')
        for line in utila.file_read(path).splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                abbrev, text = line.split(maxsplit=1)
                abbrev = abbrev.lower()
            except ValueError:
                # add single item
                abbrev = line.lower()
                text = ''
            group[abbrev].append(text)
    # avoid duplications
    result = {
        key: [item for item in utila.make_unique(value) if item
             ] for key, value in group.items()
    }
    return result
