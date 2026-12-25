# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Michael Graz. <mgraz@plan10.com>
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The external editor of the vi mode, run on the line (v in command mode)."""

from __future__ import annotations

import os

# The class is moved unchanged from pyreadline3.modes.vi, which is a legacy
# file, and keeps its exemptions here: pyproject.toml may not grow.
# ruff: noqa: D102, S306, S605, UP031
import typing

if typing.TYPE_CHECKING:
    from typing import IO

__all__ = ["ViExternalEditor"]


class ViExternalEditor:  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.vi before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.vi"

    def __init__(self, line: str | list[str]) -> None:
        if isinstance(line, type([])):
            line = "".join(line)
        file_tmp = self.get_tempfile()
        fp_tmp = self.file_open(file_tmp, "w")
        fp_tmp.write(line)  # type: ignore[arg-type]
        fp_tmp.close()
        self.run_editor(file_tmp)
        fp_tmp = self.file_open(file_tmp, "r")
        self.result = fp_tmp.read()
        fp_tmp.close()
        self.file_remove(file_tmp)

    def get_tempfile(self) -> str:
        import tempfile

        return tempfile.mktemp(prefix="readline-", suffix=".py")

    def file_open(self, filename: str, mode: str) -> IO[str]:
        return open(filename, mode)

    def file_remove(self, filename: str) -> None:
        os.remove(filename)

    def get_editor(self) -> str:
        try:
            return os.environ["EDITOR"]
        except KeyError:
            return "notepad"  # ouch

    def run_editor(self, filename: str) -> None:
        cmd = "%s %s" % (
            self.get_editor(),
            filename,
        )
        self.run_command(cmd)

    def run_command(self, command: str) -> None:
        os.system(command)
