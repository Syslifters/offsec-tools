# *****************************************************************************
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The types which the annotations of several modules share.

Import it under ``if typing.TYPE_CHECKING:`` only. It is empty when the package runs,
so it costs nothing and brings no import cycle.
"""

from __future__ import annotations

import typing

__all__: list[str] = []

if typing.TYPE_CHECKING:
    import os
    from collections.abc import Callable, Iterable, Sequence
    from typing import Any

    from .console import Event
    from .keysyms import KeyPress
    from .rlmain import BaseReadline

    #: A function which a key is bound to. What it returns is true on accept.
    Command = Callable[[Any], Any]
    #: What ``set_completer`` takes, called with a text and a state.
    Completer = Callable[[str, int], str | None]
    #: What ``open`` takes: the history functions pass it on.
    Filename = str | bytes | os.PathLike[str] | os.PathLike[bytes]
    #: What ``set_startup_hook`` and ``set_pre_input_hook`` take.
    Hook = Callable[[], object]
    #: A key as the dispatch tables name it: control, meta, shift and the key.
    KeyTuple = tuple[bool, bool, bool, str]
    #: Left, top, right and bottom; the last two are outside of it.
    Rect = tuple[int, int, int, int]

    __all__ += [
        "Any",
        "BaseReadline",
        "Callable",
        "Command",
        "Completer",
        "Event",
        "Filename",
        "Hook",
        "Iterable",
        "KeyPress",
        "KeyTuple",
        "Rect",
        "Sequence",
    ]
