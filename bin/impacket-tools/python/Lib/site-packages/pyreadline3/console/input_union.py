# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The event of a console input record, one kind of event at a time."""

from ctypes import Union

from .focus_event_record import FOCUS_EVENT_RECORD
from .key_event_record import KEY_EVENT_RECORD
from .menu_event_record import MENU_EVENT_RECORD
from .mouse_event_record import MOUSE_EVENT_RECORD
from .window_buffer_size_record import WINDOW_BUFFER_SIZE_RECORD

__all__ = ["INPUT_UNION"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += [
    "FOCUS_EVENT_RECORD",
    "KEY_EVENT_RECORD",
    "MENU_EVENT_RECORD",
    "MOUSE_EVENT_RECORD",
    "WINDOW_BUFFER_SIZE_RECORD",
]


class INPUT_UNION(Union):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.console before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.console"

    _fields_ = [
        ("KeyEvent", KEY_EVENT_RECORD),
        ("MouseEvent", MOUSE_EVENT_RECORD),
        ("WindowBufferSizeEvent", WINDOW_BUFFER_SIZE_RECORD),
        ("MenuEvent", MENU_EVENT_RECORD),
        ("FocusEvent", FOCUS_EVENT_RECORD),
    ]
