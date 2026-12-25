# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""An input event of the console and its kind."""

from ctypes import Structure, c_short

from .input_union import INPUT_UNION

__all__ = ["INPUT_RECORD"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["INPUT_UNION"]


class INPUT_RECORD(Structure):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.console before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.console"

    _fields_ = [("EventType", c_short), ("Event", INPUT_UNION)]
