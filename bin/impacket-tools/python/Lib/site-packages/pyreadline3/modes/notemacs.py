# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of ``pyreadline3.modes.not_emacs_mode``, until 4.0.

Every name of the module moved; importing one from here gives the same object,
with a ``DeprecationWarning`` which names the module to import it from.
"""

import typing

from .._moved import moved_names as _moved_names

_MOVED = {
    "NotEmacsMode": "pyreadline3.modes.not_emacs_mode",
    "basemode": "pyreadline3.modes",
    "commonprefix": "pyreadline3.modes.not_emacs_mode",
    "history": "pyreadline3.lineeditor",
    "lineobj": "pyreadline3.lineeditor",
    "log": "pyreadline3.logger",
    "logger": "pyreadline3",
}

if typing.TYPE_CHECKING:
    from .. import logger as logger
    from ..lineeditor import history as history
    from ..lineeditor import lineobj as lineobj
    from ..logger import log as log
    from . import basemode as basemode
    from .not_emacs_mode import NotEmacsMode as NotEmacsMode
    from .not_emacs_mode import commonprefix as commonprefix
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = [
    "NotEmacsMode",
    "basemode",
    "commonprefix",
    "history",
    "lineobj",
    "log",
    "logger",
]
