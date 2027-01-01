# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""A character of the console screen buffer and its attributes."""

from ctypes import Structure, c_short

from .char_union import CHAR_UNION

__all__ = ["CHAR_INFO"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["CHAR_UNION"]


class CHAR_INFO(Structure):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.console before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.console"

    _fields_ = [("Char", CHAR_UNION), ("Attributes", c_short)]
