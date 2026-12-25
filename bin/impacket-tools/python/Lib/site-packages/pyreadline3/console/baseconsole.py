from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from typing import Any

__all__: list[str] = []

# Not the interface, but star imports of pyreadline3.console.consolebase, the
# old place of this module, gave them; 4.0 drops them.
__all__ += ["baseconsole"]


class baseconsole(object):
    # Defined in pyreadline3.console.consolebase before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.console.consolebase"

    def __init__(self) -> None:
        pass

    def bell(self) -> None:
        raise NotImplementedError

    def pos(self, x: int | None = None, y: int | None = None) -> Any:
        """Move or query the window cursor."""
        raise NotImplementedError

    def size(self) -> Any:
        raise NotImplementedError

    def rectangle(
        self, rect: tuple[int, int, int, int], attr: Any = None, fill: str = " "
    ) -> None:
        """Fill Rectangle."""
        raise NotImplementedError

    def write_scrolling(self, text: str | bytes, attr: Any = None) -> int:
        """write text at current cursor position while watching for scrolling.

        If the window scrolls because you are at the bottom of the screen
        buffer, all positions that you are storing will be shifted by the
        scroll amount. For example, I remember the cursor position of the
        prompt so that I can redraw the line but if the window scrolls,
        the remembered position is off.

        This variant of write tries to keep track of the cursor position
        so that it will know when the screen buffer is scrolled. It
        returns the number of lines that the buffer scrolled.

        """
        raise NotImplementedError

    def getkeypress(self) -> Any:
        """Return next key press event from the queue, ignoring others."""
        raise NotImplementedError

    def write(self, text: str | bytes) -> Any:
        raise NotImplementedError

    def page(self, attr: Any = None, fill: str = " ") -> None:
        """Fill the entire screen."""
        raise NotImplementedError

    def isatty(self) -> bool:
        return True

    def flush(self) -> None:
        pass
