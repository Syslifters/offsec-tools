# *****************************************************************************
#       Copyright (C) 2006-2020  Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The error of a setting which cannot be read or written."""

from .readline_error import ReadlineError

__all__ = ["GetSetError"]

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["ReadlineError"]


class GetSetError(ReadlineError):  # noqa: D101, no docstring: __doc__ stays None
    # Defined in pyreadline3.error before, and still importable from there.
    # Keeping its old place keeps tracebacks, repr() and pickles unchanged.
    __module__ = "pyreadline3.error"
