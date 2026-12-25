# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""A keyboard input event of the console."""

from ctypes import Structure, c_byte, c_int, c_short

from .char_union import CHAR_UNION

__all__ = ["KEY_EVENT_RECORD"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["CHAR_UNION"]


class KEY_EVENT_RECORD(Structure):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.console before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.console"

    _fields_ = [
        ("bKeyDown", c_byte),
        ("pad2", c_byte),
        ("pad1", c_short),
        ("wRepeatCount", c_short),
        ("wVirtualKeyCode", c_short),
        ("wVirtualScanCode", c_short),
        ("uChar", CHAR_UNION),
        ("dwControlKeyState", c_int),
    ]
