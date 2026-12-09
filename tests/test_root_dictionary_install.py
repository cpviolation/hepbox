"""The installed ROOT dictionary must not point into the build tree (pip installs from git
build in a temporary directory that is deleted afterwards)."""
import importlib.util
import re
from pathlib import Path

import pytest

spec = importlib.util.find_spec("hepbox._cpp")
CPP_DIR = Path(spec.origin).parent if spec and spec.origin else None
LIBS = sorted(CPP_DIR.glob("libhepbox_root_classes.*")) if CPP_DIR else []
LIB = next((p for p in LIBS if p.suffix in (".so", ".dylib")), None)

pytestmark = pytest.mark.skipif(
    LIB is None, reason="compiled ROOT classes are not installed (editable or no-ROOT build)"
)


def test_dictionary_includes_headers_by_name_not_by_build_path():
    # the dictionary payload is compiled into the library as plain text
    includes = re.findall(rb'#include "([^"]*RooThreshold(?:DAcp)?\.h)"', LIB.read_bytes())
    assert includes, "no RooThreshold include found in the dictionary payload"
    for inc in includes:
        assert not inc.startswith(b"/"), f"absolute header path in the dictionary: {inc!r}"


def test_headers_are_installed_next_to_the_library():
    for name in ("RooThreshold.h", "RooThresholdDAcp.h"):
        assert (CPP_DIR / "include" / name).is_file()
