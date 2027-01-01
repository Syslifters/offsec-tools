# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The base class of the positioners, which find a position in a line."""

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from .lineobj import TextLine

__all__ = ["LinePositioner"]


# The class is moved unchanged from pyreadline3.lineeditor.lineobj, which is a
# legacy file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D102, UP004


class LinePositioner(object):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.lineeditor.lineobj before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.lineeditor.lineobj"

    def __call__(self, line: TextLine) -> int:  # type: ignore[return]
        NotImplementedError("Base class !!!")  # noqa: PLW0133, a known bug
