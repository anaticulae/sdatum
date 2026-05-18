#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import os

from sdatum.abbreviation import lookup as abbrev
from sdatum.check import iscity
from sdatum.check import isfirstname
from sdatum.check import isinstitution
from sdatum.check import islastname
from sdatum.check import isname
from sdatum.check import ispublisher
from sdatum.sophisticated import rate_city
from sdatum.sophisticated import rate_institution
from sdatum.sophisticated import rate_name
from sdatum.sophisticated import rate_publisher

__version__ = '0.7.4'

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
