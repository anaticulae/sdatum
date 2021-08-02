# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import collections
import functools
import os

import utila

import sdata

MAXSIZE = 1024 * 1024


@functools.lru_cache(maxsize=MAXSIZE)
def isname(name: str) -> bool:
    """\
    >>> isname('Thomas Müller')
    True
    """
    names = name.split()
    return any(isfirstname(name) or islastname(name) for name in names)


@functools.lru_cache(maxsize=MAXSIZE)
def isfirstname(name: str) -> bool:
    """\
    >>> isfirstname('Konrad')
    True
    """
    return inglobal(name, 'firstname')


@functools.lru_cache(maxsize=MAXSIZE)
def islastname(name: str) -> bool:
    """\
    >>> islastname('Hudson')
    True
    """
    return inglobal(name, 'lastname')


@functools.lru_cache(maxsize=MAXSIZE)
def isinstitution(name: str) -> bool:
    """\
    >>> isinstitution('Technische Universität Berlin')
    True
    """
    return inglobal(name, 'institution')


@functools.lru_cache(maxsize=MAXSIZE)
def iscity(name: str) -> bool:
    """\
    >>> iscity('Berlin')
    True
    """
    return inglobal(name, 'city')


@functools.lru_cache(maxsize=MAXSIZE)
def ispublisher(name: str) -> bool:
    """\
    >>> ispublisher('BRILL ACADEMIC PUBLISHERS')
    True
    """
    return inglobal(name, 'publisher')


def inglobal(item: str, varname: str) -> bool:
    value = glob(varname)
    return normalize(item) in value or normalize(item, umlaute=True) in value


def glob(varname: str) -> dict:
    globs = globals()
    try:
        value = globs[varname.upper()]
    except KeyError:
        value = load_dict(varname.lower())
        globs[varname.upper()] = value
    return value


def grouped(varname: str, length: int) -> dict:
    globs = globals()
    groupname = f'{varname}_GROUPED'.upper()
    try:
        value = globs[groupname]
    except KeyError:
        value = glob(varname)
        value: dict = groupby_length(value)
        globs[groupname] = value
    try:
        result = value[length]
    except KeyError:
        # no matching length in database
        return {}
    return result


def normalize(name: str, umlaute: bool = False) -> str:
    name = name.upper()
    if umlaute:
        name = name.replace('Ä', 'AE')
        name = name.replace('Ö', 'OE')
        name = name.replace('Ü', 'UE')
    return name


def load_dict(name: str) -> set:
    path = os.path.join(sdata.ROOT, f'sdata/dicts/{name}.dict')
    loaded = utila.file_read(path)
    data = set(loaded.splitlines())
    return data


def groupby_length(data: set) -> dict:
    collected = collections.defaultdict(set)
    for item in data:
        counted = len(item)
        collected[counted - 1].add(item)
        collected[counted].add(item)
        collected[counted + 1].add(item)
    result = dict(collected)
    return result
