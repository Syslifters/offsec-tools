# -*- coding: utf-8 -*-
# *****************************************************************************
#       Copyright (C) 2006-2020  Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of the errors, which moved to modules of their own."""

import typing

from ._moved import moved_names as _moved_names

_MOVED = {
    "GetSetError": "pyreadline3.errors",
    "ReadlineError": "pyreadline3.errors",
}

if typing.TYPE_CHECKING:
    from .errors import GetSetError as GetSetError
    from .errors import ReadlineError as ReadlineError
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = ["GetSetError", "ReadlineError"]
