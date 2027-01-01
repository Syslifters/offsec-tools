# -*- coding: ISO-8859-1 -*-


from __future__ import annotations

import os
import re
import sys
import typing

from .ansi_state import AnsiState as _AnsiState

if typing.TYPE_CHECKING:
    from .ansi_state import AnsiState

__all__ = ["AnsiWriter"]

# Not the interface, but star imports of pyreadline3.console.ansi, the old
# place of this module, gave them; 4.0 drops them.
__all__ += [
    "defaultstate",
    "escape_parts",
    "terminal_escape",
    "trtable",
    "write_color",
    "write_color_old",
]

# The classes and functions were defined in pyreadline3.console.ansi before,
# and are still importable from there. Keeping their old place keeps repr()
# and pickles unchanged.
_OLD_MODULE = "pyreadline3.console.ansi"


terminal_escape = re.compile("(\001?\033\\[[0-9;]*m\002?)")
escape_parts = re.compile("\001?\033\\[([0-9;]*)m\002?")


defaultstate = _AnsiState(False, False, "white")

trtable = {
    0: "black",
    1: "red",
    2: "green",
    3: "yellow",
    4: "blue",
    5: "magenta",
    6: "cyan",
    7: "white",
}


class AnsiWriter(object):
    __module__ = _OLD_MODULE

    def __init__(self, default: int | AnsiState = defaultstate) -> None:
        if isinstance(defaultstate, _AnsiState):
            self.defaultstate: AnsiState = default  # type: ignore[assignment]
        else:
            self.defaultstate = _AnsiState()  # type: ignore[unreachable]
            self.defaultstate.winattr = defaultstate

    def write_color(
        self, text: str, attr: int | AnsiState | None = None
    ) -> tuple[int, list[tuple[AnsiState, str]]]:
        """write text at current cursor position and interpret color escapes.

        return the number of characters written.
        """
        if isinstance(attr, _AnsiState):
            defaultstate = attr
        elif attr is None:  # use attribute form initial console
            attr = self.defaultstate.copy()
        else:
            defaultstate = _AnsiState()
            defaultstate.winattr = attr
            attr = defaultstate
        chunks = terminal_escape.split(text)
        n = 0  # count the characters we actually write, omitting the escapes
        res = []
        for chunk in chunks:
            m = escape_parts.match(chunk)
            if m:
                parts = m.group(1).split(";")
                if len(parts) == 1 and parts[0] == "0":
                    attr = self.defaultstate.copy()
                    continue
                for part in parts:
                    if part == "0":  # No text attribute
                        attr = self.defaultstate.copy()
                        attr.bold = False
                    elif part == "7":  # switch on reverse
                        attr.inverse = True
                    # switch on bold (i.e. intensify foreground color)
                    elif part == "1":
                        attr.bold = True
                    elif len(part) == 2:
                        if part == "22":  # Normal foreground color
                            attr.bold = False
                        elif "30" <= part <= "37":  # set foreground color
                            attr.color = trtable[int(part) - 30]
                        elif part == "39":  # Default foreground color
                            attr.color = self.defaultstate.color
                        elif "40" <= part <= "47":  # set background color
                            attr.background = trtable[int(part) - 40]
                        elif part == "49":  # Default background color
                            attr.background = self.defaultstate.background
                continue
            n += len(chunk)

            res.append((attr.copy(), chunk))

        return n, res

    def parse_color(
        self, text: str, attr: int | AnsiState | None = None
    ) -> tuple[int, list[int]]:
        n, res = self.write_color(text, attr)
        return n, [attr.winattr for attr, text in res]


def write_color(
    text: str, attr: int | AnsiState | None = None
) -> tuple[int, list[tuple[AnsiState, str]]]:
    a = AnsiWriter(defaultstate)
    return a.write_color(text, attr)


def write_color_old(text: str, attr: int | None = None) -> list[tuple[str, str]]:
    """write text at current cursor position and interpret color escapes.

    return the number of characters written.
    """
    res = []
    chunks = terminal_escape.split(text)
    n = 0  # count the characters we actually write, omitting the escapes
    if attr is None:  # use attribute from initial console
        attr = 15
    for chunk in chunks:
        m = escape_parts.match(chunk)
        if m:
            for part in m.group(1).split(";"):
                if part == "0":  # No text attribute
                    attr = 0
                elif part == "7":  # switch on reverse
                    attr |= 0x4000
                # switch on bold (i.e. intensify foreground color)
                if part == "1":
                    attr |= 0x08
                elif len(part) == 2 and "30" <= part <= "37":  # set foreground color
                    part = int(part) - 30
                    # we have to mirror bits
                    attr = (
                        (attr & ~0x07)
                        | ((part & 0x1) << 2)
                        | (part & 0x2)
                        | ((part & 0x4) >> 2)
                    )
                elif len(part) == 2 and "40" <= part <= "47":  # set background color
                    part = int(part) - 40
                    # we have to mirror bits
                    attr = (
                        (attr & ~0x70)
                        | ((part & 0x1) << 6)
                        | ((part & 0x2) << 4)
                        | ((part & 0x4) << 2)
                    )
                # ignore blink, underline and anything we don't understand
            continue
        n += len(chunk)
        if chunk:
            res.append(("0x%x" % attr, chunk))
    return res


write_color.__module__ = _OLD_MODULE
write_color_old.__module__ = _OLD_MODULE


# trtable={0:"black",1:"red",2:"green",3:"yellow",4:"blue",5:"magenta",6:"cyan",7:"white"}
