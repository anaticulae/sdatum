# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os
import re

import utila

import sdata

SDATA = os.path.join(sdata.ROOT, 'sdata/dicts')
FIRSTNAME = os.path.join(SDATA, 'firstname.dict')
LASTNAME = os.path.join(SDATA, 'lastname.dict')


def improve(path, unique=None):
    if not unique:
        unique = {}
    loaded = utila.file_read(path).splitlines()
    # remove newlines, make unique
    loaded = {item for item in loaded if item.strip()}
    # split multiple names
    loaded = ' '.join(loaded)
    loaded: set = set(loaded.split())
    # remove special chars
    loaded = {item for item in loaded if not invalid(item)}
    # remove duplicates
    loaded = {item for item in loaded if item not in unique}
    result = utila.NEWLINE.join(sorted(loaded))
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
    print('firstname', flush=True)
    FIRST = improve(FIRSTNAME)
    utila.file_replace(FIRSTNAME, FIRST)
    UNIQUE = set(utila.file_read(FIRSTNAME).splitlines())
    print('lastname', flush=True)
    LAST = improve(LASTNAME, unique=UNIQUE)
    utila.file_replace(LASTNAME, LAST)
    print('done', flush=True)
