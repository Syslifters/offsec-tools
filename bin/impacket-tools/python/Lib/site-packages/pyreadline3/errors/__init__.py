# *****************************************************************************
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The exceptions of pyreadline3, each in a module of its own.

Import them from here: ``from pyreadline3.errors import ReadlineError``.
Each class keeps the ``__module__`` of the module which defined it first,
so that ``repr()``, tracebacks and pickles stay the same.
"""

from .escape_history import EscapeHistory
from .get_set_error import GetSetError
from .leave_mode_try_next import LeaveModeTryNext
from .mock_console_error import MockConsoleError
from .not_a_word_error import NotAWordError
from .readline_error import ReadlineError

__all__ = [
    "EscapeHistory",
    "GetSetError",
    "LeaveModeTryNext",
    "MockConsoleError",
    "NotAWordError",
    "ReadlineError",
]
