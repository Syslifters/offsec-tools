from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from ..keysyms import KeyPress

__all__ = ["Event"]


class Event(object):
    """Represent events from the console."""

    # A subclass sets those which its kind of event has.
    type: str
    char: str
    keycode: int
    keyinfo: KeyPress
    keysym: str
    state: int
    x: int
    y: int
    height: int
    width: int | None

    def __init__(self, console: object, input: object) -> None:
        pass

    def __repr__(self) -> str:
        """Display an event for debugging."""
        if self.type in ["KeyPress", "KeyRelease"]:
            chr = self.char
            if ord(chr) < ord("A"):
                chr = "?"
            s = "%s char='%s'%d keysym='%s' keycode=%d:%x state=%x keyinfo=%s" % (
                self.type,
                chr,
                ord(self.char),
                self.keysym,
                self.keycode,
                self.keycode,
                self.state,
                self.keyinfo,
            )
        elif self.type in ["Motion", "Button"]:
            s = "%s x=%d y=%d state=%x" % (self.type, self.x, self.y, self.state)
        elif self.type == "Configure":
            s = "%s w=%d h=%d" % (self.type, self.width, self.height)  # type: ignore[str-format]
        elif self.type in ["FocusIn", "FocusOut"]:
            s = self.type
        elif self.type == "Menu":
            s = "%s state=%x" % (self.type, self.state)
        else:
            s = "unknown event type"
        return s


#    def __str__(self):
#        return "('%s',%s,%s,%s)"%(self.char,self.key,self.state,self.keyinfo)
