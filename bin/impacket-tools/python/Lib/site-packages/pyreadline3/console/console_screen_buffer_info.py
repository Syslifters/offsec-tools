# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The size, cursor and window of a console screen buffer."""

from ctypes import Structure, c_short

from .coord import COORD
from .small_rect import SMALL_RECT

__all__ = ["CONSOLE_SCREEN_BUFFER_INFO"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["COORD", "SMALL_RECT"]


class CONSOLE_SCREEN_BUFFER_INFO(Structure):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.console before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.console"

    _fields_ = [
        ("dwSize", COORD),
        ("dwCursorPosition", COORD),
        ("wAttributes", c_short),
        ("srWindow", SMALL_RECT),
        ("dwMaximumWindowSize", COORD),
    ]
