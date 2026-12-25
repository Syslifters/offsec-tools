# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************


from __future__ import annotations

import typing

from .. import clipboard
from .._moved import moved_names as _moved_names
from ..errors import NotAWordError as _NotAWordError
from ..unicode_helper import biter, ensure_unicode
from . import wordmatcher
from .current_word_line_slice import CurrentWord as _CurrentWord
from .end_of_line_positioner import EndOfLine as _EndOfLine
from .line_positioner import LinePositioner as _LinePositioner
from .line_slice import LineSlice as _LineSlice
from .mark import Mark as _Mark
from .next_char_positioner import NextChar as _NextChar
from .next_word_end_positioner import NextWordEnd as _NextWordEnd
from .next_word_start_positioner import NextWordStart as _NextWordStart
from .point_positioner import Point as _Point
from .prev_char_positioner import PrevChar as _PrevChar
from .prev_space_positioner import PrevSpace as _PrevSpace
from .prev_word_end_positioner import PrevWordEnd as _PrevWordEnd
from .prev_word_start_positioner import PrevWordStart as _PrevWordStart
from .start_of_line_positioner import StartOfLine as _StartOfLine
from .word_end_positioner import WordEnd as _WordEnd  # noqa: F401, for all_positioners
from .word_start_positioner import WordStart as _WordStart  # noqa: F401, for all_positioners

_MOVED = {
    "CurrentWord": "pyreadline3.lineeditor",
    "EndOfLine": "pyreadline3.lineeditor",
    "LinePositioner": "pyreadline3.lineeditor",
    "LineSlice": "pyreadline3.lineeditor",
    "Mark": "pyreadline3.lineeditor",
    "NextChar": "pyreadline3.lineeditor",
    "NextWordEnd": "pyreadline3.lineeditor",
    "NextWordStart": "pyreadline3.lineeditor",
    "NotAWordError": "pyreadline3.errors",
    "Point": "pyreadline3.lineeditor",
    "PointSlice": "pyreadline3.lineeditor",
    "PrevChar": "pyreadline3.lineeditor",
    "PrevSpace": "pyreadline3.lineeditor",
    "PrevWordEnd": "pyreadline3.lineeditor",
    "PrevWordStart": "pyreadline3.lineeditor",
    "StartOfLine": "pyreadline3.lineeditor",
    "WordEnd": "pyreadline3.lineeditor",
    "WordStart": "pyreadline3.lineeditor",
}

if typing.TYPE_CHECKING:
    from typing_extensions import Self

    from .._types import Any, Iterable
    from ..errors import NotAWordError as NotAWordError
    from .current_word_line_slice import CurrentWord as CurrentWord
    from .end_of_line_positioner import EndOfLine as EndOfLine
    from .line_positioner import LinePositioner as LinePositioner
    from .line_slice import LineSlice as LineSlice
    from .mark import Mark as Mark
    from .next_char_positioner import NextChar as NextChar
    from .next_word_end_positioner import NextWordEnd as NextWordEnd
    from .next_word_start_positioner import NextWordStart as NextWordStart
    from .point_line_slice import PointSlice as PointSlice
    from .point_positioner import Point as Point
    from .prev_char_positioner import PrevChar as PrevChar
    from .prev_space_positioner import PrevSpace as PrevSpace
    from .prev_word_end_positioner import PrevWordEnd as PrevWordEnd
    from .prev_word_start_positioner import PrevWordStart as PrevWordStart
    from .start_of_line_positioner import StartOfLine as StartOfLine
    from .word_end_positioner import WordEnd as WordEnd
    from .word_start_positioner import WordStart as WordStart

    _Key = int | slice | LineSlice | LinePositioner
    _Text = typing.Union[str, list[str], "TextLine"]
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

__all__ = ["ReadLineTextBuffer", "kill_ring_to_clipboard"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += [
    "NextWord", "NextWordLineSlice", "PrevWord", "PrevWordLineSlice", "TextLine",
    "all_positioners", "biter", "clipboard", "ensure_unicode", "k", "q", "quote_char",
    "show_pos", "test_positioner", "wordmatcher",
]


# set to true to copy every addition to kill ring to clipboard
kill_ring_to_clipboard = False


def quote_char(c: str) -> str | None:  # type: ignore[return]
    if ord(c) > 0:
        return c


k = _Mark()

all_positioners = sorted(
    [
        (value.__class__.__name__.replace("Positioner", ""), value)
        for key, value in globals().items()
        if isinstance(value, _LinePositioner)
    ]
)

class NextWordLineSlice(_LineSlice):
    def __call__(self, line: TextLine) -> slice:
        work = TextLine(line)
        work.point = _NextWordStart
        start = work.point
        stop = _NextWordEnd(work)
        return slice(start, stop)


NextWord = NextWordLineSlice()


class PrevWordLineSlice(_LineSlice):
    def __call__(self, line: TextLine) -> slice:
        work = TextLine(line)
        work.point = _PrevWordEnd
        stop = work.point
        start = _PrevWordStart(work)
        return slice(start, stop)


PrevWord = PrevWordLineSlice()


class TextLine(object):
    def __init__(
        self, txtstr: _Text, point: int | None = None, mark: int | None = None
    ) -> None:
        self.line_buffer: list[str] = []
        self._point = 0
        self.mark = -1
        self.undo_stack: list[TextLine] = []
        self.overwrite = False
        if isinstance(txtstr, TextLine):  # copy
            self.line_buffer = txtstr.line_buffer[:]
            if point is None:
                self.point = txtstr.point
            else:
                self.point = point
            if mark is None:
                self.mark = txtstr.mark
            else:
                self.mark = mark
        else:
            self._insert_text(txtstr)
            if point is None:
                self.point = 0
            else:
                self.point = point
            if mark is None:
                self.mark = -1
            else:
                self.mark = mark
        self.is_word_token = wordmatcher.is_word_token
        self.next_start_segment = wordmatcher.next_start_segment
        self.next_end_segment = wordmatcher.next_end_segment
        self.prev_start_segment = wordmatcher.prev_start_segment
        self.prev_end_segment = wordmatcher.prev_end_segment

    def push_undo(self) -> None:
        l_text = self.get_line_text()
        if self.undo_stack and l_text == self.undo_stack[-1].get_line_text():
            self.undo_stack[-1].point = self.point
        else:
            self.undo_stack.append(self.copy())

    def pop_undo(self) -> None:
        if len(self.undo_stack) >= 2:
            self.undo_stack.pop()
            self.set_top_undo()
            self.undo_stack.pop()
        else:
            self.reset_line()
            self.undo_stack = []

    def set_top_undo(self) -> None:
        if self.undo_stack:
            undo = self.undo_stack[-1]
            self.line_buffer = undo.line_buffer
            self.point = undo.point
            self.mark = undo.mark
        else:
            pass

    def __repr__(self) -> str:
        return 'TextLine("%s",point=%s,mark=%s)' % (
            self.line_buffer,
            self.point,
            self.mark,
        )

    def copy(self) -> Self:
        return self.__class__(self)

    def set_point(self, value: int | LinePositioner) -> None:
        if isinstance(value, _LinePositioner):
            value = value(self)
        assert value <= len(self.line_buffer)
        if value > len(self.line_buffer):
            value = len(self.line_buffer)
        self._point = value

    def get_point(self) -> int:
        return self._point

    if typing.TYPE_CHECKING:

        @property
        def point(self) -> int: ...
        @point.setter
        def point(self, value: int | LinePositioner) -> None: ...
    else:
        point = property(get_point, set_point)

    def visible_line_width(self, position: int | LinePositioner = _Point) -> int:
        """Return the visible width of the text up to position."""
        extra_char_width = len(
            [None for c in self[:position].line_buffer if 0x2013 <= ord(c) <= 0xFFFD]
        )
        return (  # type: ignore[no-any-return]
            len(self[:position].quoted_text())
            + self[:position].line_buffer.count("\t") * 7
            + extra_char_width
        )

    def quoted_text(self) -> str:
        quoted = [quote_char(c) for c in self.line_buffer]
        return "".join(map(ensure_unicode, quoted))  # type: ignore[arg-type]

    def get_line_text(self) -> str:
        buf = self.line_buffer
        buf = list(map(ensure_unicode, buf))
        return "".join(buf)

    def set_line(self, text: str, cursor: int | None = None) -> None:
        self.line_buffer = [c for c in str(text)]
        if cursor is None:
            self.point = len(self.line_buffer)
        else:
            self.point = cursor

    def reset_line(self) -> None:
        self.line_buffer = []
        self.point = 0

    def end_of_line(self) -> None:
        self.point = len(self.line_buffer)

    def _insert_text(self, text: str | list[str], argument: int = 1) -> None:
        text = text * argument
        if self.overwrite:
            for c in biter(text):
                self.line_buffer[self.point] = c
                self.point += 1
        else:
            for c in biter(text):
                self.line_buffer.insert(self.point, c)
                self.point += 1

    def __getitem__(self, key: _Key | tuple[Any, ...]) -> Any:
        # Check if key is LineSlice, convert to regular slice
        # and continue processing
        if isinstance(key, _LineSlice):
            key = key(self)
        if isinstance(key, slice):
            if key.step is None:
                pass
            else:
                raise RuntimeError('step is not "None"')
            if key.start is None:
                start = _StartOfLine(self)
            elif isinstance(key.start, _LinePositioner):
                start = key.start(self)
            else:
                start = key.start
            if key.stop is None:
                stop = _EndOfLine(self)
            elif isinstance(key.stop, _LinePositioner):
                stop = key.stop(self)
            else:
                stop = key.stop
            return self.__class__(self.line_buffer[start:stop], point=0)
        elif isinstance(key, _LinePositioner):
            return self.line_buffer[key(self)]
        elif isinstance(key, tuple):
            # Multiple slice not allowed
            raise IndexError("Cannot use step in line buffer indexing")
        else:
            return self.line_buffer[key]

    def __delitem__(self, key: _Key) -> None:
        point = self.point
        if isinstance(key, _LineSlice):
            key = key(self)
        if isinstance(key, slice):
            start = key.start
            stop = key.stop
            if isinstance(start, _LinePositioner):
                start = start(self)
            elif start is None:
                start = 0
            if isinstance(stop, _LinePositioner):
                stop = stop(self)
            elif stop is None:
                stop = _EndOfLine(self)
        elif isinstance(key, _LinePositioner):
            start = key(self)
            stop = start + 1
        else:
            start = key
            stop = key + 1
        prev = self.line_buffer[:start]
        rest = self.line_buffer[stop:]
        self.line_buffer = prev + rest
        if point > stop:
            self.point = point - (stop - start)
        elif point >= start and point <= stop:
            self.point = start

    def __setitem__(self, key: _Key, value: _Text) -> None:
        if isinstance(key, _LineSlice):
            key = key(self)
        if isinstance(key, slice):
            start = key.start
            stop = key.stop
        elif isinstance(key, _LinePositioner):
            start = key(self)
            stop = start + 1
        else:
            start = key
            stop = key + 1
        prev = self.line_buffer[:start]
        value = self.__class__(value).line_buffer
        rest = self.line_buffer[stop:]
        out = prev + value + rest
        if len(out) >= len(self):
            self.point = len(self)
        self.line_buffer = out

    def __len__(self) -> int:
        return len(self.line_buffer)

    def upper(self) -> Self:
        self.line_buffer = [x.upper() for x in self.line_buffer]
        return self

    def lower(self) -> Self:
        self.line_buffer = [x.lower() for x in self.line_buffer]
        return self

    def capitalize(self) -> Self:
        self.set_line(self.get_line_text().capitalize(), self.point)
        return self

    def startswith(self, txt: str) -> bool:
        return self.get_line_text().startswith(txt)

    def endswith(self, txt: str) -> bool:
        return self.get_line_text().endswith(txt)

    def __contains__(self, txt: str) -> bool:
        return txt in self.get_line_text()


class ReadLineTextBuffer(TextLine):
    def __init__(
        self, txtstr: _Text, point: int | None = None, mark: int | None = None
    ) -> None:
        super().__init__(txtstr, point, mark)
        self.enable_win32_clipboard = True
        self.selection_mark = -1
        self.enable_selection = True
        self.kill_ring: list[TextLine] = []

    def __repr__(self) -> str:
        return "ReadLineTextBuffer" '("%s",point=%s,mark=%s,selection_mark=%s)' % (
            self.line_buffer,
            self.point,
            self.mark,
            self.selection_mark,
        )

    def insert_text(self, char: str | list[str], argument: int = 1) -> None:
        self.delete_selection()
        self.selection_mark = -1
        self._insert_text(char, argument)

    def to_clipboard(self) -> None:
        if self.enable_win32_clipboard:
            clipboard.set_clipboard_text(self.get_line_text())

    # Movement
    def beginning_of_line(self) -> None:
        self.selection_mark = -1
        self.point = _StartOfLine

    def end_of_line(self) -> None:
        self.selection_mark = -1
        self.point = _EndOfLine

    def forward_char(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_char(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _NextChar

    def backward_char(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_char(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _PrevChar

    def forward_word(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_word(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _NextWordStart

    def backward_word(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_word(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _PrevWordStart

    def forward_word_end(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_word_end(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _NextWordEnd

    def backward_word_end(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_word_end(-argument)
        self.selection_mark = -1
        for _ in range(argument):
            self.point = _NextWordEnd

    # Movement select
    def beginning_of_line_extend_selection(self) -> None:
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        self.point = _StartOfLine

    def end_of_line_extend_selection(self) -> None:
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        self.point = _EndOfLine

    def forward_char_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_char_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _NextChar

    def backward_char_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_char_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _PrevChar

    def forward_word_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_word_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _NextWordStart

    def backward_word_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_word_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _PrevWordStart

    def forward_word_end_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_word_end_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _NextWordEnd

    def backward_word_end_extend_selection(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_word_end_extend_selection(-argument)
        if self.enable_selection and self.selection_mark < 0:
            self.selection_mark = self.point
        for _ in range(argument):
            self.point = _PrevWordEnd

    # delete
    def delete_selection(self) -> bool:
        if self.enable_selection and self.selection_mark >= 0:
            if self.selection_mark < self.point:
                del self[self.selection_mark : self.point]
                self.selection_mark = -1
            else:
                del self[self.point : self.selection_mark]
                self.selection_mark = -1
            return True
        else:
            self.selection_mark = -1
            return False

    def delete_char(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_delete_char(-argument)
        if self.delete_selection():
            argument -= 1
        for _ in range(argument):
            del self[_Point]

    def backward_delete_char(self, argument: int = 1) -> None:
        if argument < 0:
            self.delete_char(-argument)
        if self.delete_selection():
            argument -= 1
        for _ in range(argument):
            if self.point > 0:
                self.backward_char()
                self.delete_char()

    def forward_delete_word(self, argument: int = 1) -> None:
        if argument < 0:
            self.backward_delete_word(-argument)
        if self.delete_selection():
            argument -= 1
        for _ in range(argument):
            del self[_Point:_NextWordStart]

    def backward_delete_word(self, argument: int = 1) -> None:
        if argument < 0:
            self.forward_delete_word(-argument)
        if self.delete_selection():
            argument -= 1
        for _ in range(argument):
            del self[_PrevWordStart:_Point]

    def delete_current_word(self) -> None:
        if not self.delete_selection():
            del self[_CurrentWord]
        self.selection_mark = -1

    def delete_horizontal_space(self) -> None:
        if self[_Point] in " \t":
            del self[_PrevWordEnd:_NextWordStart]
        self.selection_mark = -1

    # Case
    def upcase_word(self) -> None:
        p = self.point
        try:
            self[_CurrentWord] = self[_CurrentWord].upper()
            self.point = p
        except _NotAWordError:
            pass

    def downcase_word(self) -> None:
        p = self.point
        try:
            self[_CurrentWord] = self[_CurrentWord].lower()
            self.point = p
        except _NotAWordError:
            pass

    def capitalize_word(self) -> None:
        p = self.point
        try:
            self[_CurrentWord] = self[_CurrentWord].capitalize()
            self.point = p
        except _NotAWordError:
            pass

    # Transpose
    def transpose_chars(self) -> None:
        p2 = _Point(self)
        if p2 == 0:
            return
        elif p2 == len(self):
            p2 = p2 - 1
        p1 = p2 - 1
        self[p2], self[p1] = self[p1], self[p2]
        self.point = p2 + 1

    def transpose_words(self) -> None:
        word1 = TextLine(self)
        word2 = TextLine(self)
        if self.point == len(self):
            word2.point = _PrevWordStart
            word1.point = _PrevWordStart(word2)
        else:
            word1.point = _PrevWordStart
            word2.point = _NextWordStart
        stop1 = _NextWordEnd(word1)
        stop2 = _NextWordEnd(word2)
        start1 = word1.point
        start2 = word2.point
        self[start2:stop2] = word1[_Point:_NextWordEnd]
        self[start1:stop1] = word2[_Point:_NextWordEnd]
        self.point = stop2

    # Kill
    def kill_line(self) -> None:
        self.add_to_kill_ring(self[self.point :])
        del self.line_buffer[self.point :]

    def kill_whole_line(self) -> None:
        self.add_to_kill_ring(self[:])
        del self[:]

    def backward_kill_line(self) -> None:
        del self[_StartOfLine:_Point]

    def unix_line_discard(self) -> None:
        del self[_StartOfLine:_Point]

    def kill_word(self) -> None:
        """Kills to next word ending"""
        del self[_Point:_NextWordEnd]

    def backward_kill_word(self) -> None:
        """Kills to next word ending"""
        if not self.delete_selection():
            del self[_PrevWordStart:_Point]
        self.selection_mark = -1

    def forward_kill_word(self) -> None:
        """Kills to next word ending"""
        if not self.delete_selection():
            del self[_Point:_NextWordEnd]
        self.selection_mark = -1

    def unix_word_rubout(self) -> None:
        if not self.delete_selection():
            del self[_PrevSpace:_Point]
        self.selection_mark = -1

    def kill_region(self) -> None:
        pass

    def copy_region_as_kill(self) -> None:
        pass

    def copy_backward_word(self) -> None:
        pass

    def copy_forward_word(self) -> None:
        pass

    def yank(self) -> None:
        self.paste_from_kill_ring()

    def yank_pop(self) -> None:
        pass

    # Mark
    def set_mark(self) -> None:
        self.mark = self.point

    def exchange_point_and_mark(self) -> None:
        pass

    def copy_region_to_clipboard(self) -> None:  # ()
        """Copy the text in the region to the windows clipboard."""
        if self.enable_win32_clipboard:
            mark = min(self.mark, len(self.line_buffer))
            cursor = min(self.point, len(self.line_buffer))
            if self.mark == -1:
                return
            begin = min(cursor, mark)
            end = max(cursor, mark)
            toclipboard = "".join(self.line_buffer[begin:end])
            clipboard.set_clipboard_text(toclipboard)

    def copy_selection_to_clipboard(self) -> None:  # ()
        """Copy the text in the region to the windows clipboard."""
        if (
            self.enable_win32_clipboard
            and self.enable_selection
            and self.selection_mark >= 0
        ):
            selection_mark = min(self.selection_mark, len(self.line_buffer))
            cursor = min(self.point, len(self.line_buffer))
            if self.selection_mark == -1:
                return
            begin = min(cursor, selection_mark)
            end = max(cursor, selection_mark)
            toclipboard = "".join(self.line_buffer[begin:end])
            clipboard.set_clipboard_text(toclipboard)

    def cut_selection_to_clipboard(self) -> None:  # ()
        self.copy_selection_to_clipboard()
        self.delete_selection()

    # Paste from the kill ring
    def add_to_kill_ring(self, txt: TextLine) -> None:
        self.kill_ring = [txt]
        if kill_ring_to_clipboard:
            clipboard.set_clipboard_text(txt.get_line_text())

    def paste_from_kill_ring(self) -> None:
        if self.kill_ring:
            self.insert_text(self.kill_ring[0])  # type: ignore[arg-type]


q: TextLine = ReadLineTextBuffer("asff asFArw  ewrWErhg", point=8)
q = TextLine("asff asFArw  ewrWErhg", point=8)


def show_pos(buff: TextLine, pos: int, chr: str = ".") -> str:
    l_n = len(buff.line_buffer)

    def choice(is_bool: bool) -> str:
        if is_bool:
            return chr
        else:
            return " "
    return "".join([choice(pos == idx) for idx in range(l_n + 1)])


def test_positioner(
    buff: TextLine, points: Iterable[int], positioner: LinePositioner
) -> None:
    print((" %s " % positioner.__class__.__name__).center(40, "-"))
    buffstr = buff.line_buffer
    print('"%s"' % (buffstr))
    for point in points:
        b = TextLine(buff, point=point)
        out = [" "] * (len(buffstr) + 1)
        pos = positioner(b)
        if pos == point:
            out[pos] = "&"
        else:
            out[point] = "."
            out[pos] = "^"
        print('"%s"' % ("".join(out)))
