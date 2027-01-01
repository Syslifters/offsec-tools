# *****************************************************************************
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************

"""The old place of ``pyreadline3.modes.base_mode``, until 4.0.

Every name of the module moved; importing one from here gives the same object,
with a ``DeprecationWarning`` which names the module to import it from.
"""

import typing

from .._moved import moved_names as _moved_names

_MOVED = {
    "BaseMode": "pyreadline3.modes.base_mode",
    "ReadlineError": "pyreadline3.errors",
    "clipboard": "pyreadline3",
    "commonprefix": "pyreadline3.modes.base_mode",
    "ensure_str": "pyreadline3.unicode_helper",
    "ensure_unicode": "pyreadline3.unicode_helper",
    "history": "pyreadline3.lineeditor",
    "is_callable": "pyreadline3.py3k_compat",
    "is_ironpython": "pyreadline3.py3k_compat",
    "lineobj": "pyreadline3.lineeditor",
    "log": "pyreadline3.logger",
    "make_key_press_from_key_description": "pyreadline3.keysyms",
}

if typing.TYPE_CHECKING:
    from .. import clipboard as clipboard
    from ..errors import ReadlineError as ReadlineError
    from ..keysyms import (
        make_key_press_from_key_description as make_key_press_from_key_description,
    )
    from ..lineeditor import history as history
    from ..lineeditor import lineobj as lineobj
    from ..logger import log as log
    from ..py3k_compat import is_callable as is_callable
    from ..py3k_compat import is_ironpython as is_ironpython
    from ..unicode_helper import ensure_str as ensure_str
    from ..unicode_helper import ensure_unicode as ensure_unicode
    from .base_mode import BaseMode as BaseMode
    from .base_mode import commonprefix as commonprefix
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

# Everything moved: a star import still gives the names it gave before, each
# with its DeprecationWarning, until 4.0.
__all__ = [
    "BaseMode",
    "ReadlineError",
    "clipboard",
    "commonprefix",
    "ensure_str",
    "ensure_unicode",
    "history",
    "is_callable",
    "is_ironpython",
    "lineobj",
    "log",
    "make_key_press_from_key_description",
]
