# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The incremental search prompt of the Emacs mode (Control-r, Control-s)."""

from __future__ import annotations

# The class is moved unchanged from pyreadline3.modes.emacs, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D400, E712, UP004, UP031
import typing

from ..lineeditor import Point
from ..logger import log

if typing.TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Any

    from ..keysyms import KeyPress
    from ..lineeditor.line_history import LineHistory
    from ..lineeditor.lineobj import ReadLineTextBuffer
    from ..rlmain import BaseReadline

__all__ = ["IncrementalSearchPromptMode"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["Point", "log"]


class IncrementalSearchPromptMode(object):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.emacs before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.emacs"

    # What the mode has which this class is a part of.
    _bell: Any
    _history: LineHistory
    forward_search_history: Callable[[KeyPress], None]
    key_dispatch: dict[tuple[bool, bool, bool, str], Callable[[Any], Any]]
    l_buffer: ReadLineTextBuffer
    previous_func: Callable[[Any], Any] | None
    process_keyevent_queue: list[Callable[[KeyPress], bool | None]]
    prompt: str | bytes
    # What it keeps while the prompt is open.
    subsearch_fun: Callable[[str], str]
    subsearch_old_line: str
    subsearch_oldprompt: str | bytes
    subsearch_query: str
    line: Any  # text, or what processing a key returned
    reverse_search_history: Callable[[KeyPress], None]

    def __init__(self, rlobj: BaseReadline) -> None:
        pass

    def _process_incremental_search_keyevent(self, keyinfo: KeyPress) -> bool | None:  # type: ignore[return]
        log("_process_incremental_search_keyevent")
        keytuple = keyinfo.tuple()
        # dispatch_func = self.key_dispatch.get(keytuple, default)
        revtuples = []
        fwdtuples = []
        for ktuple, func in self.key_dispatch.items():
            if func == self.reverse_search_history:
                revtuples.append(ktuple)
            elif func == self.forward_search_history:
                fwdtuples.append(ktuple)

        log("IncrementalSearchPromptMode %s %s" % (keyinfo, keytuple))
        if keyinfo.key_name == "backspace":
            self.subsearch_query = self.subsearch_query[:-1]
            if len(self.subsearch_query) > 0:
                self.line = self.subsearch_fun(self.subsearch_query)
            else:
                self._bell()
                self.line = ""  # empty query means no search result
        elif keyinfo.key_name in ["return", "escape"]:
            self._bell()
            self.prompt = self.subsearch_oldprompt
            self.process_keyevent_queue = self.process_keyevent_queue[:-1]
            self._history.history_cursor = len(self._history.history)
            if keyinfo.key_name == "escape":
                self.l_buffer.set_line(self.subsearch_old_line)
            return True
        elif keyinfo.key_name:
            pass
        elif keytuple in revtuples:
            self.subsearch_fun = self._history.reverse_search_history
            self.subsearch_prompt = "reverse-i-search%d`%s': "
            self.line = self.subsearch_fun(self.subsearch_query)
        elif keytuple in fwdtuples:
            self.subsearch_fun = self._history.forward_search_history
            self.subsearch_prompt = "forward-i-search%d`%s': "
            self.line = self.subsearch_fun(self.subsearch_query)
        elif keyinfo.control == False and keyinfo.meta == False:
            self.subsearch_query += keyinfo.char
            self.line = self.subsearch_fun(self.subsearch_query)
        else:
            pass
        self.prompt = self.subsearch_prompt % (
            self._history.history_cursor,
            self.subsearch_query,
        )
        self.l_buffer.set_line(self.line)

    def _init_incremental_search(
        self, searchfun: Callable[[str], str], init_event: KeyPress
    ) -> None:
        """Initialize search prompt"""
        log("init_incremental_search")
        self.subsearch_query = ""
        self.subsearch_fun = searchfun
        self.subsearch_old_line = self.l_buffer.get_line_text()

        queue = self.process_keyevent_queue
        queue.append(self._process_incremental_search_keyevent)

        self.subsearch_oldprompt = self.prompt

        if (
            self.previous_func != self.reverse_search_history
            and self.previous_func != self.forward_search_history
        ):
            self.subsearch_query = self.l_buffer[0:Point].get_line_text()

        if self.subsearch_fun == self.reverse_search_history:  # type: ignore[comparison-overlap]
            self.subsearch_prompt = "reverse-i-search%d`%s': "  # type: ignore[unreachable]
        else:
            self.subsearch_prompt = "forward-i-search%d`%s': "

        self.prompt = self.subsearch_prompt % (self._history.history_cursor, "")

        if self.subsearch_query:
            self.line = self._process_incremental_search_keyevent(init_event)
        else:
            self.line = ""
