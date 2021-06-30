# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import utila

import sdata


def isname(name: str) -> bool:
    """\
    >>> isname('Thomas Müller')
    True
    """
    names = name.split()
    return any(isfirst(name) or islast(name) for name in names)


def isfirst(name: str) -> bool:
    """\
    >>> isfirst('Konrad')
    True
    """
    name = normalize(name)
    global FIRST  # pylint:disable=global-statement
    if not FIRST:
        FIRST = load_dict('firstname')
    return normalize(name) in FIRST or normalize(name, umlaute=True) in FIRST


def islast(name: str) -> bool:
    """\
    >>> islast('Hudson')
    True
    """
    name = normalize(name)
    global LAST  # pylint:disable=global-statement
    if not LAST:
        LAST = load_dict('lastname')
    return normalize(name) in LAST or normalize(name, umlaute=True) in LAST


def isinstitution(name: str) -> bool:
    """\
    >>> isinstitution('Technische Universität Berlin')
    True
    """
    global UNI  # pylint:disable=global-statement
    if not UNI:
        UNI = load_dict('institutions')
    return normalize(name) in UNI or normalize(name, umlaute=True) in UNI


def iscity(name: str) -> bool:
    """\
    >>> iscity('Berlin')
    True
    """
    global CITY  # pylint:disable=global-statement
    if not CITY:
        CITY = load_dict('city')
    return normalize(name) in CITY or normalize(name, umlaute=True) in CITY


def ispublisher(name: str) -> bool:
    """\
    >>> ispublisher('BRILL ACADEMIC PUBLISHERS')
    True
    """
    global PUB  # pylint:disable=global-statement
    if not PUB:
        PUB = load_dict('publisher')
    return normalize(name) in PUB or normalize(name, umlaute=True) in PUB


def normalize(name: str, umlaute: bool = False) -> str:
    name = name.upper()
    if umlaute:
        name = name.replace('Ä', 'AE')
        name = name.replace('Ö', 'OE')
        name = name.replace('Ü', 'UE')
    return name


def load_dict(name: str) -> set:
    path = os.path.join(sdata.ROOT, f'sdata/{name}.dict')
    loaded = utila.file_read(path)
    data = set(loaded.splitlines())
    return data


FIRST = None
LAST = None
UNI = None
CITY = None
PUB = None
