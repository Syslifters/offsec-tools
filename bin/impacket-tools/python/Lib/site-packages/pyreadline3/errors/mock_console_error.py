# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The error of the stand-in console when something tries to change it."""

__all__ = ["MockConsoleError"]


class MockConsoleError(Exception):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.rlmain before, and still importable from there.
    # Keeping its old place keeps tracebacks, repr() and pickles unchanged.
    __module__ = "pyreadline3.rlmain"
