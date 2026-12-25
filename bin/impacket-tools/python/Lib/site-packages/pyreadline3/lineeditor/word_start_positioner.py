# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The positioner of the start of the word at the point."""

from __future__ import annotations

# The class comes from pyreadline3.lineeditor.lineobj, which is a legacy file,
# and keeps its exemptions here: pyproject.toml may not grow.
# No docstrings: __doc__ stays None.
# ruff: noqa: D101, D102
import typing

from ..errors import NotAWordError
from .line_positioner import LinePositioner
from .point_positioner import Point
from .prev_word_start_positioner import PrevWordStart

if typing.TYPE_CHECKING:
    from .lineobj import TextLine

__all__ = ["WordStart", "WordStartPositioner"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LinePositioner", "NotAWordError", "Point", "PrevWordStart"]


class WordStartPositioner(LinePositioner):
    def __call__(self, line: TextLine) -> int:
        if line.is_word_token(line.get_line_text()[Point(line) : Point(line) + 1]):
            if Point(line) > 0 and line.is_word_token(
                line.get_line_text()[Point(line) - 1 : Point(line)]
            ):
                return PrevWordStart(line)
            else:
                return line.point
        else:
            raise NotAWordError("Point is not in a word")


WordStart = WordStartPositioner()
