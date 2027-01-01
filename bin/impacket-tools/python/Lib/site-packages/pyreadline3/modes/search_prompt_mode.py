# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The non-incremental search prompt of the Emacs mode (Meta-p, Meta-n)."""

from __future__ import annotations

# The class is moved unchanged from pyreadline3.modes.emacs, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D205, D209, E712, UP004, UP031
import typing

from ..logger import log

if typing.TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Any

    from ..keysyms import KeyPress
    from ..lineeditor.line_history import LineHistory
    from ..lineeditor.lineobj import ReadLineTextBuffer
    from ..rlmain import BaseReadline

__all__ = ["SearchPromptMode"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["log"]


class SearchPromptMode(object):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.emacs before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.emacs"

    # What the mode has which this class is a part of.
    _bell: Any
    _history: LineHistory
    l_buffer: ReadLineTextBuffer
    process_keyevent_queue: list[Callable[[KeyPress], bool | None]]
    prompt: str | bytes
    # What it keeps while the prompt is open.
    non_inc_oldline: ReadLineTextBuffer
    non_inc_oldprompt: str | bytes
    non_inc_query: str

    def __init__(self, rlobj: BaseReadline) -> None:
        pass

    def _process_non_incremental_search_keyevent(  # type: ignore[return]
        self, keyinfo: KeyPress
    ) -> bool | None:
        keytuple = keyinfo.tuple()
        log("SearchPromptMode %s %s" % (keyinfo, keytuple))
        history = self._history

        if keyinfo.key_name == "backspace":
            self.non_inc_query = self.non_inc_query[:-1]
        elif keyinfo.key_name in ["return", "escape"]:
            if self.non_inc_query:
                if self.non_inc_direction == -1:
                    res = history.reverse_search_history(self.non_inc_query)
                else:
                    res = history.forward_search_history(self.non_inc_query)

            self._bell()
            self.prompt = self.non_inc_oldprompt
            self.process_keyevent_queue = self.process_keyevent_queue[:-1]
            self._history.history_cursor = len(self._history.history)
            if keyinfo.key_name == "escape":
                self.l_buffer = self.non_inc_oldline
            else:
                self.l_buffer.set_line(res)
            return False
        elif keyinfo.key_name:
            pass
        elif keyinfo.control == False and keyinfo.meta == False:
            self.non_inc_query += keyinfo.char
        else:
            pass
        self.prompt = self.non_inc_oldprompt + ":" + self.non_inc_query  # type: ignore[operator]

    def _init_non_i_search(self, direction: int) -> None:
        self.non_inc_direction = direction
        self.non_inc_query = ""
        self.non_inc_oldprompt = self.prompt
        self.non_inc_oldline = self.l_buffer.copy()
        self.l_buffer.reset_line()
        self.prompt = self.non_inc_oldprompt + ":"  # type: ignore[operator]
        queue = self.process_keyevent_queue
        queue.append(self._process_non_incremental_search_keyevent)

    def non_incremental_reverse_search_history(self, e: object) -> None:  # (M-p)
        """Search backward starting at the current line and moving up
        through the history as necessary using a non-incremental search for
        a string supplied by the user."""
        return self._init_non_i_search(-1)

    def non_incremental_forward_search_history(self, e: object) -> None:  # (M-n)
        """Search forward starting at the current line and moving down
        through the the history as necessary using a non-incremental search
        for a string supplied by the user."""
        return self._init_non_i_search(1)
