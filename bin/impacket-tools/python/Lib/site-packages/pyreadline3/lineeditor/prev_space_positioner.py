# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The positioner of the start of the text before the point."""

from __future__ import annotations

# The class comes from pyreadline3.lineeditor.lineobj, which is a legacy file,
# and keeps its exemptions here: pyproject.toml may not grow.
# No docstrings: __doc__ stays None.
# ruff: noqa: D101, D102
import typing

from .line_positioner import LinePositioner

if typing.TYPE_CHECKING:
    from .lineobj import TextLine

__all__ = ["PrevSpace", "PrevSpacePositioner"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LinePositioner"]


class PrevSpacePositioner(LinePositioner):
    def __call__(self, line: TextLine) -> int:
        point = line.point
        if line[point - 1 : point].get_line_text() == " ":
            while point > 0 and line[point - 1 : point].get_line_text() == " ":
                point -= 1
        while point > 0 and line[point - 1 : point].get_line_text() != " ":
            point -= 1
        return point


PrevSpace = PrevSpacePositioner()
