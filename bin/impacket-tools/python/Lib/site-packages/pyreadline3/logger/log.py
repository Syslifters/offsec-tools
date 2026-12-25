# -*- coding: utf-8 -*-
# *****************************************************************************
#     Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#     Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

from ..unicode_helper import ensure_str
from .logger import LOGGER

__all__ = ["log"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LOGGER", "ensure_str"]


def log(record: str) -> None:
    s = ensure_str(record)

    LOGGER.debug(s)
