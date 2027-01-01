# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Michael Graz. <mgraz@plan10.com>
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The list of the vi mode which refuses negative indexes."""

from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from typing import Any

__all__ = ["vi_list"]


# The class is moved unchanged from pyreadline3.modes.vi, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D400


class vi_list(list):  # type: ignore[type-arg]
    """This is a list that cannot have a negative index"""

    # Defined in pyreadline3.modes.vi before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.vi"

    def __getitem__(self, key: Any) -> Any:
        try:
            if int(key) < 0:
                raise IndexError
        except ValueError:
            pass
        return list.__getitem__(self, key)
