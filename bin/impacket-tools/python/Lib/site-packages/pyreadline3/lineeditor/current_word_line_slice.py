# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The slice of the word at the point."""

from __future__ import annotations

# The class comes from pyreadline3.lineeditor.lineobj, which is a legacy file,
# and keeps its exemptions here: pyproject.toml may not grow.
# No docstrings: __doc__ stays None.
# ruff: noqa: D101, D102
import typing

from .line_slice import LineSlice
from .word_end_positioner import WordEnd
from .word_start_positioner import WordStart

if typing.TYPE_CHECKING:
    from .lineobj import TextLine

__all__ = ["CurrentWord", "CurrentWordLineSlice"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LineSlice", "WordEnd", "WordStart"]


class CurrentWordLineSlice(LineSlice):
    def __call__(self, line: TextLine) -> slice:
        return slice(WordStart(line), WordEnd(line), None)


CurrentWord = CurrentWordLineSlice()
