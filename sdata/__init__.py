#==============================================================================
# C O P Y R I G H T
#------------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
#==============================================================================

import os

from sdata.abbreviation import lookup as abbrev
from sdata.check import iscity
from sdata.check import isfirstname
from sdata.check import isinstitution
from sdata.check import islastname
from sdata.check import isname
from sdata.check import ispublisher
from sdata.sophisticated import rate_city
from sdata.sophisticated import rate_institution
from sdata.sophisticated import rate_name
from sdata.sophisticated import rate_publisher

__version__ = '0.7.2'

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
