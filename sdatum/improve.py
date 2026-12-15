# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os
import re

import utilo

import sdatum
import sdatum.check

SDATA = os.path.join(sdatum.ROOT, 'sdatum/dicts')
FIRSTNAME = os.path.join(SDATA, 'firstname.dict')
LASTNAME = os.path.join(SDATA, 'lastname.dict')
STOPWORDS = os.path.join(SDATA, 'stopwords.dict')


def improve(path, unique=None):
    if not unique:
        unique = {}
    loaded = utilo.file_read(path).splitlines()
    # remove newlines, make unique
    loaded = {item for item in loaded if item.strip()}
    # split multiple names
    loaded = ' '.join(loaded)
    loaded: set = set(loaded.split())
    # remove special chars
    loaded = {item for item in loaded if not invalid(item)}
    # remove duplicates
    loaded = {item for item in loaded if item not in unique}
    result = utilo.NEWLINE.join(sorted(loaded))
    return result


def invalid(name) -> bool:
    """\
    >>> invalid('AAA')
    True
    """
    if len(name) <= 3:
        # min name length
        return True
    if any(ord(char) >= 385 for char in name):
        # ƁOƳ
        return True
    if any(char in name for char in '!#()[]:./*%^&$<>=-{}1234567890'):
        return True
    if re.search(r'(\w)\1\1', name):
        # 3 chars equal
        return True
    return False


if __name__ == "__main__":
    STOP = set(utilo.file_read(STOPWORDS).splitlines())
    STOP = STOP | {sdatum.check.normalize(item, umlaute=True) for item in STOP}
    print('firstname', flush=True)
    FIRST = improve(FIRSTNAME, unique=STOP)
    utilo.file_replace(FIRSTNAME, FIRST)
    UNIQUE = set(utilo.file_read(FIRSTNAME).splitlines())
    print('lastname', flush=True)
    LAST = improve(LASTNAME, unique=UNIQUE | STOP)
    utilo.file_replace(LASTNAME, LAST)
    print('done', flush=True)
