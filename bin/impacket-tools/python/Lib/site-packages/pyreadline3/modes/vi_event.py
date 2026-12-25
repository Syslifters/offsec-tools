# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Michael Graz. <mgraz@plan10.com>
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The stand-in key event which the vi mode passes to its own commands."""

from __future__ import annotations

__all__ = ["ViEvent"]


# The class is moved unchanged from pyreadline3.modes.vi, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.


class ViEvent:  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.vi before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.vi"

    def __init__(self, char: str) -> None:
        self.char = char
