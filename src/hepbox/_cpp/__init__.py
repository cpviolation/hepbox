"""Native C++ extension namespace for hepbox."""

import os as _os
import sys as _sys
from pathlib import Path as _Path

# The ROOT dictionary of RooThreshold and RooThresholdDAcp includes its headers by name.
# They are installed in ``include/`` next to the compiled library, so ROOT has to be told
# where to look. ROOT_INCLUDE_PATH is read when ROOT starts, so this does not import ROOT
# (the package stays lazy); if ROOT is already loaded, its interpreter is told directly.
_include_dir = _Path(__file__).parent / "include"
if _include_dir.is_dir():
    _inc = str(_include_dir)
    _paths = [p for p in _os.environ.get("ROOT_INCLUDE_PATH", "").split(_os.pathsep) if p]
    if _inc not in _paths:
        _os.environ["ROOT_INCLUDE_PATH"] = _os.pathsep.join([_inc] + _paths)
    _root = _sys.modules.get("ROOT")
    if _root is not None:
        _root.gInterpreter.AddIncludePath(_inc)

from ._core import evaluate_threshold, evaluate_threshold_dacp

__all__ = ["evaluate_threshold", "evaluate_threshold_dacp"]
