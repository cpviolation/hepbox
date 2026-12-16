# Installation

hepbox needs **Python 3.11 or later**. Install it from
[PyPI](https://pypi.org/project/hepbox/):

```bash
pip install hepbox
```

Optional extras:

| Extra | Adds | Install with |
|---|---|---|
| `test` | `pytest`, `pytest-cov` | `pip install "hepbox[test]"` |
| `docs` | MkDocs, Material theme, mkdocstrings, mkdocs-jupyter | `pip install "hepbox[docs]"` |
| `standalone` | `cppyy`, for using compiled classes without a full ROOT install | `pip install "hepbox[standalone]"` |

!!! info "`pip install hepbox` does not include the compiled RooFit PDFs"
    ROOT cannot be installed from PyPI, so the wheel that `pip install hepbox`
    downloads is pure Python. Everything works with it, including `hepbox.fit`
    when PyROOT is available, except the two compiled RooFit PDFs (see
    [Compiled RooFit PDFs](guide/fitting.md#compiled-roofit-pdfs)). To get them,
    build hepbox from source in an environment where ROOT is available, either
    from the source package on PyPI:

    ```bash
    pip install --no-binary hepbox hepbox
    ```

    or from the GitHub repository (add `@vX.Y.Z` to the URL to install a given
    release):

    ```bash
    pip install "hepbox @ git+https://github.com/cpviolation/hepbox.git"
    ```

    Both build the package with
    [scikit-build-core](https://scikit-build-core.readthedocs.io), so they need
    CMake 3.20 or later and a C++17 compiler. CMake builds the two PDFs and
    their Python bindings if it finds ROOT; if not, it prints a warning, skips
    them, and you get the same pure-Python installation as from the wheel.

For development, clone the repository and install it in editable mode:

```bash
git clone https://github.com/cpviolation/hepbox.git
cd hepbox
pip install -e ".[test,docs]"
```

## ROOT is optional

Only `hepbox.fit` and `hepbox.root_helpers` (and
`io.get_rdf`) need [PyROOT](https://root.cern). Everything else uses NumPy,
pandas, uproot, awkward and matplotlib.

Importing the package is cheap: `import hepbox` does not import ROOT,
pandas, uproot or matplotlib. A submodule's dependencies are only imported when
you first use it (for example `hepbox.fit` or
`from hepbox import fit`).

Check for ROOT before you call ROOT-dependent code:

```python
from hepbox import is_root_available, require_root

if is_root_available():
    from hepbox.fit import FitUtils
else:
    print("PyROOT is not available in this environment")

require_root()  # or fail fast: raises ImportError with a clear message
```

### Using ROOT with a virtual environment

ROOT is usually installed system-wide (Homebrew, conda-forge, LCG views), not
inside your virtual environment. Two conditions must hold:

1. The virtual environment uses **the same Python version ROOT was built
   against**. Check it with `root-config --python-version`.
2. The ROOT Python modules are on the environment's path.

With [conda-forge](https://anaconda.org/conda-forge/root), installing `root`
in the same environment takes care of both.

With [uv](https://docs.astral.sh/uv/), the repository ships a wrapper,
`scripts/uv-root`, that runs `uv`, looks for `root-config` and, if it finds
it, writes a `.pth` file into `.venv` so that `import ROOT` works:

```bash
./scripts/uv-root sync --extra test
./scripts/uv-root run python -c "import ROOT; print(ROOT.__file__)"
```

You can alias it (`alias uv='./scripts/uv-root'`) to use it for every `uv`
command in the repository. If a Jupyter kernel using the environment cannot
find ROOT, run `./scripts/uv-root sync` again and restart the kernel.

## Troubleshooting

`Use cmake.version instead of cmake.minimum-version`
:   You have an old copy of `pyproject.toml`. With scikit-build-core 0.8 or
    later the CMake requirement must be written as
    `[tool.scikit-build.cmake] version = ">=3.20"`.

`hepbox.evaluate_threshold is None`
:   The native extension was not built (ROOT was not found at install time) or
    cannot be loaded. Reinstall with ROOT available, in a fresh environment.

`ImportError` from `require_root()`
:   PyROOT cannot be imported. See
    [Using ROOT with a virtual environment](#using-root-with-a-virtual-environment).
