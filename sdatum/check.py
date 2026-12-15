# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import collections
import functools
import os

import utilo

import sdatum

MAXSIZE = 1024 * 1024


@functools.lru_cache(maxsize=MAXSIZE)
def isname(name: str) -> bool:
    """\
    >>> isname('Thomas Müller')
    True
    >>> isname('für')
    False
    """
    name = name.replace('-', ' ')
    names = name.split()
    return any(isfirstname(name) or islastname(name) for name in names)


@functools.lru_cache(maxsize=MAXSIZE)
def isfirstname(name: str) -> bool:
    """\
    >>> isfirstname('Konrad')
    True
    >>> isfirstname('für')
    False
    """
    return inglobal(name, 'firstname')


@functools.lru_cache(maxsize=MAXSIZE)
def islastname(name: str) -> bool:
    """\
    >>> islastname('Hudson')
    True
    >>> islastname('für')
    False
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
    value = load_dict(varname)
    return normalize(item) in value or normalize(item, umlaute=True) in value


@functools.lru_cache(maxsize=None)
def grouped(varname: str, length: int) -> dict:
    result = groupby(varname)
    try:
        result = result[length]
    except KeyError:
        # no matching length in database
        return {}
    return result


@functools.lru_cache
def groupby(name: str) -> dict:
    loaded = load_dict(name)
    result = groupby_length(loaded)
    return result


@functools.lru_cache
def load_dict(name: str) -> set:
    name = name.lower()
    path = os.path.join(sdatum.ROOT, f'sdatum/dicts/{name}.dict')
    loaded = utilo.file_read(path)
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


@functools.lru_cache
def normalize(name: str, umlaute: bool = False) -> str:
    name = utilo.normalize_whitespaces(name)
    name = name.upper()
    name = name.replace('-', ' ')
    name = name.replace(' ZU ', ' ')
    if umlaute:
        name = name.replace('Ä', 'AE')
        name = name.replace('Ö', 'OE')
        name = name.replace('Ü', 'UE')
    return name
