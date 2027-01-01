# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The signal of a key prompt to leave and pass the key to the mode below."""

__all__ = ["LeaveModeTryNext"]


class LeaveModeTryNext(Exception):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.modes.emacs before, and still importable
    # from there. Keeping its old place keeps repr() and pickles unchanged.
    __module__ = "pyreadline3.modes.emacs"
