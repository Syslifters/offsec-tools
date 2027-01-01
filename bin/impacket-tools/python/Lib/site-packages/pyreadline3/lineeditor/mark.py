# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The positioner of the mark."""

from __future__ import annotations

# The class is moved unchanged from pyreadline3.lineeditor.lineobj, which is a
# legacy file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D102
import typing

from .line_positioner import LinePositioner

if typing.TYPE_CHECKING:
    from .lineobj import TextLine

__all__ = ["Mark"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LinePositioner"]


class Mark(LinePositioner):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.lineeditor.lineobj before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.lineeditor.lineobj"

    def __call__(self, line: TextLine) -> int:
        return line.mark
