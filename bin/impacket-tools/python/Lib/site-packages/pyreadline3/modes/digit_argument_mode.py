# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The numeric argument prompt of the Emacs mode (Meta-digit)."""

from __future__ import annotations

# The class is moved unchanged from pyreadline3.modes.emacs, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D400, E712, F841, UP004, UP031
import typing

from ..errors import LeaveModeTryNext
from ..logger import log

if typing.TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Any

    from ..keysyms import KeyPress
    from ..lineeditor.lineobj import ReadLineTextBuffer
    from ..rlmain import BaseReadline

__all__ = ["DigitArgumentMode"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["LeaveModeTryNext", "log"]


class DigitArgumentMode(object):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.emacs before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.emacs"

    # What the mode has which this class is a part of.
    argument: int
    console: Any
    l_buffer: ReadLineTextBuffer
    process_keyevent_queue: list[Callable[[KeyPress], bool | None]]
    prompt: str | bytes
    # What it keeps while the prompt is open.
    _digit_argument_oldprompt: str | bytes

    def __init__(self, rlobj: BaseReadline) -> None:
        pass

    def _process_digit_argument_keyevent(self, keyinfo: KeyPress) -> bool | None:  # type: ignore[return]
        log("DigitArgumentMode.keyinfo %s" % keyinfo)
        keytuple = keyinfo.tuple()
        log("DigitArgumentMode.keytuple %s %s" % (keyinfo, keytuple))
        if keyinfo.key_name in ["return"]:
            self.prompt = self._digit_argument_oldprompt
            self.process_keyevent_queue = self.process_keyevent_queue[:-1]
            return True
        elif keyinfo.key_name:
            pass
        elif (
            keyinfo.char in "0123456789"
            and keyinfo.control == False
            and keyinfo.meta == False
        ):
            log("arg %s %s" % (self.argument, keyinfo.char))
            self.argument = self.argument * 10 + int(keyinfo.char)
        else:
            self.prompt = self._digit_argument_oldprompt
            raise LeaveModeTryNext
        self.prompt = "(arg: %s) " % self.argument

    def _init_digit_argument(self, keyinfo: KeyPress) -> None:
        """Initialize search prompt"""
        c = self.console
        line = self.l_buffer.get_line_text()
        self._digit_argument_oldprompt = self.prompt
        queue = self.process_keyevent_queue
        queue = self.process_keyevent_queue
        queue.append(self._process_digit_argument_keyevent)

        if keyinfo.char == "-":
            self.argument = -1
        elif keyinfo.char in "0123456789":
            self.argument = int(keyinfo.char)
        log("<%s> %s" % (self.argument, type(self.argument)))
        self.prompt = "(arg: %s) " % self.argument
        log("arg-init %s %s" % (self.argument, keyinfo.char))
