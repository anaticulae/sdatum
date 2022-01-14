# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import pytest
import utila

import sdata

NAMES = utila.splitlines("""
Bernard Putz
Fernando Blümel
Cathleen Kuhl
Karl Jessel
Fred Eimer
Necati Vogt Ditschlerin
Juliana Jopich
Mariechen Nohlmans
Fabian Mude
Pawel Hermighausen
Theodora Schomber
Günter Stiffel
Frau Johanne Zorbach
Mattias Schulz
Klaus Dieter Thies
Urs Oestrovsky
Hanny Henschel
Elizabeth Eberhardt
Stephan Baum
Romuald Seifert
""")


@pytest.mark.parametrize(
    'failure',
    (
        pytest.param(0),
        pytest.param(1, marks=pytest.mark.xfail),
        pytest.param(2, marks=pytest.mark.xfail),
    ),
)
def test_name(failure):
    for name in NAMES:
        name = scramble(name, failure=failure)
        assert sdata.isname(name), name


def scramble(text: str, failure: int = 1, seed: float = 0.5) -> str:
    """\
    >>> scramble('Helmut')
    'Hulmet'
    >>> scramble('MAXIMUS HELMUTUS BONUS', failure=2)
    'MAUIMUB HELMXTUS SONUS'
    """
    changes = utila.choose_random(
        utila.ranged_list(len(text)),
        count=failure * 2,
        seed=seed,
    )
    for first, second in zip(changes[::2], changes[1::2]):
        # TODO: THERE MUST BE A BETTER WAY
        buf = text[first]
        text = text[0:first] + text[second] + text[first + 1:]
        text = text[0:second] + buf + text[second + 1:]
    return text
