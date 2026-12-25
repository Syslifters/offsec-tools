# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The colors and intensity of console text, as ANSI and Windows know them."""

from __future__ import annotations

__all__ = ["AnsiState"]


# The class is moved unchanged from pyreadline3.console.ansi, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D102, UP004, UP031


class AnsiState(object):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.console.ansi before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.ansi"

    def __init__(
        self,
        bold: bool = False,
        inverse: bool = False,
        color: str = "white",
        background: str = "black",
        backgroundbold: bool = False,
    ) -> None:
        self.bold = bold
        self.inverse = inverse
        self.color = color
        self.background = background
        self.backgroundbold = backgroundbold

    trtable = {
        "black": 0,
        "red": 4,
        "green": 2,
        "yellow": 6,
        "blue": 1,
        "magenta": 5,
        "cyan": 3,
        "white": 7,
    }
    revtable = dict(zip(trtable.values(), trtable.keys()))

    def get_winattr(self) -> int:
        attr = 0
        if self.bold:
            attr |= 0x0008
        if self.backgroundbold:
            attr |= 0x0080
        if self.inverse:
            attr |= 0x4000
        attr |= self.trtable[self.color]
        attr |= self.trtable[self.background] << 4
        return attr

    def set_winattr(self, attr: int) -> None:
        self.bold = bool(attr & 0x0008)
        self.backgroundbold = bool(attr & 0x0080)
        self.inverse = bool(attr & 0x4000)
        self.color = self.revtable[attr & 0x0007]
        self.background = self.revtable[(attr & 0x0070) >> 4]

    winattr = property(get_winattr, set_winattr)

    def __repr__(self) -> str:
        return (
            "AnsiState(bold=%s,inverse=%s,color=%9s,"
            "background=%9s,backgroundbold=%s)# 0x%x"
            % (
                self.bold,
                self.inverse,
                '"%s"' % self.color,
                '"%s"' % self.background,
                self.backgroundbold,
                self.winattr,
            )
        )

    def copy(self) -> AnsiState:
        x = AnsiState()
        x.bold = self.bold
        x.inverse = self.inverse
        x.color = self.color
        x.background = self.background
        x.backgroundbold = self.backgroundbold
        return x
