# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of ``pyreadline3.console.ansi_writer``, until 4.0.

Every name of the module moved; importing one from here gives the same object,
with a ``DeprecationWarning``.
"""

import typing

from .._moved import moved_names as _moved_names

_MOVED = {
    "AnsiState": "pyreadline3.console",
    "AnsiWriter": "pyreadline3.console",
    "defaultstate": "pyreadline3.console.ansi_writer",
    "escape_parts": "pyreadline3.console.ansi_writer",
    "terminal_escape": "pyreadline3.console.ansi_writer",
    "trtable": "pyreadline3.console.ansi_writer",
    "write_color": "pyreadline3.console.ansi_writer",
    "write_color_old": "pyreadline3.console.ansi_writer",
}

if typing.TYPE_CHECKING:
    from .ansi_state import AnsiState as AnsiState
    from .ansi_writer import AnsiWriter as AnsiWriter
    from .ansi_writer import defaultstate as defaultstate
    from .ansi_writer import escape_parts as escape_parts
    from .ansi_writer import terminal_escape as terminal_escape
    from .ansi_writer import trtable as trtable
    from .ansi_writer import write_color as write_color
    from .ansi_writer import write_color_old as write_color_old
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = [
    "AnsiWriter",
    "defaultstate",
    "escape_parts",
    "terminal_escape",
    "trtable",
    "write_color",
    "write_color_old",
]
