# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""check.schema() for tests that swap a few links or facts and read the report.

The parts below read only the committed files of this repository, never the swapped input (check.ld, source_links), so all such
tests of one process share one real run of each part. A test that changes files on disk must not use this module.
"""
import contextlib
import copy
import functools
import io
import os
import sys
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check as C  # noqa: E402
import check_properties  # noqa: E402
import check_visibility  # noqa: E402
import grounds_state  # noqa: E402
import vnext_corpus  # noqa: E402
import vnext_theses  # noqa: E402

PARTS = ((check_visibility, "check"), (vnext_corpus, "check"), (vnext_theses, "check"), (grounds_state, "verify"), (check_properties, "check"))


def _once(fn):
    memo = {}

    def shared(*a):
        key = repr(a)
        if key not in memo:
            memo[key] = fn(*a)
        return copy.deepcopy(memo[key])
    return shared


SHARED = [(module, name, _once(getattr(module, name))) for module, name in PARTS]
_read = functools.lru_cache(maxsize=None)(C.ld)


def part(module, name="check"):
    """The shared run of one part, for a test of that part on this repository."""
    return next(fn for m, n, fn in SHARED if (m, n) == (module, name))(C.ROOT)


def ld(path):
    """check.ld of a committed file, parsed once; every caller gets its own copy."""
    return copy.deepcopy(_read(path))


def schema(swap=lambda path: None):
    """(exit code, report) of check.schema(). `swap(path)` returns the data to use instead of the file, or None to read the file."""
    def read(path):
        got = swap(str(path))
        return ld(path) if got is None else got

    with contextlib.ExitStack() as s:
        for module, name, fn in SHARED:
            s.enter_context(mock.patch.object(module, name, fn))
        s.enter_context(mock.patch.object(C, "ld", read))
        s.enter_context(mock.patch.dict(os.environ, {C.IN_SUITE: "1"}))   # the modules that schema() starts are tests of their own
        out = s.enter_context(contextlib.redirect_stdout(io.StringIO()))
        rc = C.schema()
    return rc, out.getvalue()
