# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of ``pyreadline3.modes.emacs_mode``, until 4.0.

Every name of the module moved; importing one from here gives the same object,
with a ``DeprecationWarning`` which names the module to import it from.
"""

import typing

from .._moved import moved_names as _moved_names

_MOVED = {
    "DigitArgumentMode": "pyreadline3.modes.digit_argument_mode",
    "EmacsMode": "pyreadline3.modes.emacs_mode",
    "IncrementalSearchPromptMode": "pyreadline3.modes.incremental_search_prompt_mode",
    "LeaveModeTryNext": "pyreadline3.errors",
    "Point": "pyreadline3.lineeditor",
    "SearchPromptMode": "pyreadline3.modes.search_prompt_mode",
    "basemode": "pyreadline3.modes",
    "commonprefix": "pyreadline3.modes.emacs_mode",
    "lineobj": "pyreadline3.lineeditor",
    "log": "pyreadline3.logger",
}

if typing.TYPE_CHECKING:
    from ..errors import LeaveModeTryNext as LeaveModeTryNext
    from ..lineeditor import Point as Point
    from ..lineeditor import lineobj as lineobj
    from ..logger import log as log
    from . import basemode as basemode
    from .digit_argument_mode import (
        DigitArgumentMode as DigitArgumentMode,
    )
    from .emacs_mode import EmacsMode as EmacsMode
    from .emacs_mode import commonprefix as commonprefix
    from .incremental_search_prompt_mode import (
        IncrementalSearchPromptMode as IncrementalSearchPromptMode,
    )
    from .search_prompt_mode import (
        SearchPromptMode as SearchPromptMode,
    )
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = [
    "EmacsMode",
    "Point",
    "basemode",
    "commonprefix",
    "lineobj",
    "log",
]
