# The names kept for star imports come from the star import of rlmain.
# ruff: noqa: F405

# -*- coding: utf-8 -*-
# *****************************************************************************
#       Copyright (C) 2003-2006 Gary Bishop.
#       Copyright (C) 2006-2020 Jorgen Stenarson. <jorgen.stenarson@bostream.nu>
#       Copyright (C) 2020 Bassem Girgis. <brgirgis@gmail.com>
#
#  Distributed under the terms of the BSD License.  The full license is in
#  the file COPYING, distributed as part of this software.
# *****************************************************************************


# os, re, sys, time and glob: the star import of rlmain copied them before
# rlmain had __all__, so the package imports them itself to keep them.
import os
import re
import sys
import time
import typing
from glob import glob
from importlib.metadata import PackageNotFoundError, version
from platform import system

from . import (
    clipboard,
    console,
    lineeditor,
    logger,
    modes,
    rlmain,
    unicode_helper,
)
from ._moved import moved_names as _moved_names
from .rlmain import *

# The star import copies no name which rlmain serves with a warning.
_MOVED = {
    "MockConsole": "pyreadline3.console",
    "MockConsoleError": "pyreadline3.errors",
}

if typing.TYPE_CHECKING:
    from .console import MockConsole as MockConsole
    from .errors import MockConsoleError as MockConsoleError
else:
    __getattr__, __dir__ = _moved_names(__name__, _MOVED)

__all__ = [
    "clipboard",
    "console",
    "lineeditor",
    "logger",
    "modes",
    "rlmain",
    "unicode_helper",
]

# Every other public name of the package: ``from pyreadline3 import *`` gave
# them before __all__ existed. Not the interface; 4.0 drops them.
__all__ += [
    "BaseReadline",
    "GetSetError",
    "PackageNotFoundError",
    "Readline",
    "ReadlineError",
    "default_prompt",
    "editingmodes",
    "ensure_str",
    "ensure_unicode",
    "errors",
    "execfile",
    "glob",
    "history",
    "is_callable",
    "is_ironpython",
    "keysyms",
    "lineobj",
    "log",
    "make_key_press_from_key_description",
    "os",
    "py3k_compat",
    "pyreadline3",
    "re",
    "sys",
    "time",
    "typing",
    "version",
]

_S = system()

if _S.lower() != "windows":
    raise RuntimeError("pyreadline3 is for Windows only, not {}.".format(_S))

del system, _S

try:
    __version__ = version("pyreadline3")
except PackageNotFoundError:
    # package is not installed
    pass
