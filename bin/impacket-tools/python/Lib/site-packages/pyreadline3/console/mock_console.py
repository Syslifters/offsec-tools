# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The stand-in console of a readline object which has no real console yet."""

from __future__ import annotations

# The class is moved unchanged from pyreadline3.rlmain, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D102, D205, UP004
from ..errors import MockConsoleError

__all__ = ["MockConsole"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["MockConsoleError"]


class MockConsole(object):
    """object used during refactoring. Should raise errors when someone tries
    to use it.
    """

    # Defined in pyreadline3.rlmain before, and still importable from there.
    # Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.rlmain"

    def __setattr__(self, _name: str, _value: object) -> None:
        raise MockConsoleError("Should not try to get attributes from MockConsole")

    def cursor(self, size: int = 50) -> None:
        pass
