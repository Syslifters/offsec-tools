# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of ``pyreadline3.lineeditor.line_history``, until 4.0.

Every name of the module moved; importing one from here gives the same object,
with a ``DeprecationWarning`` which names the module to import it from.
"""

import typing

from .._moved import moved_names as _moved_names

_MOVED = {
    "EscapeHistory": "pyreadline3.errors",
    "LineHistory": "pyreadline3.lineeditor.line_history",
    "ensure_str": "pyreadline3.unicode_helper",
    "ensure_unicode": "pyreadline3.unicode_helper",
    "lineobj": "pyreadline3.lineeditor",
    "log": "pyreadline3.logger",
}

if typing.TYPE_CHECKING:
    from ..errors import EscapeHistory as EscapeHistory
    from ..logger import log as log
    from ..unicode_helper import ensure_str as ensure_str
    from ..unicode_helper import ensure_unicode as ensure_unicode
    from . import lineobj as lineobj
    from .line_history import LineHistory as LineHistory
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = [
    "LineHistory",
    "ensure_str",
    "ensure_unicode",
    "lineobj",
    "log",
]
