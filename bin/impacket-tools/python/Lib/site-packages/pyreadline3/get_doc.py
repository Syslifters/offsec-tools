from __future__ import annotations

import sys
import textwrap
import typing

from .py3k_compat import is_callable

if typing.TYPE_CHECKING:
    from typing import Any

__all__: list[str] = []

# Not the interface, but star imports of this module gave them; 4.0 drops them.
__all__ += ["get_doc", "get_rest", "is_callable", "rl"]


rlmain = sys.modules["readline"]
rl = rlmain.rl


def get_doc(rl_: Any) -> list[tuple[str, str]]:
    methods = [(x, getattr(rl_, x)) for x in dir(rl_) if is_callable(getattr(rl_, x))]
    return [(x, m.__doc__) for x, m in methods if m.__doc__]


def get_rest(rl_: Any) -> list[str]:
    q = get_doc(rl_)
    out = []
    for funcname, doc in q:
        out.append(funcname)
        out.append("\n".join(textwrap.wrap(doc, 80, initial_indent="   ")))
        out.append("")
    return out
