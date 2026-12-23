# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Private bridge from the stock exporter to its build-time compositor."""

import ctypes as c
from functools import lru_cache
from pathlib import Path


class _Layer(c.Structure):
    _fields_ = [("rgba", c.c_char_p), ("material", c.c_uint32)]


@lru_cache(maxsize=1)
def library():
    path = Path(__file__).resolve().parents[2] / "build/libvetrio_export.so"
    lib = c.CDLL(str(path))
    lib.vetrio_get_design_hash.restype = c.c_char_p
    lib.vetrio_compose.argtypes = [c.POINTER(_Layer), c.c_uint32, c.c_uint32, c.c_uint32, c.c_void_p]
    lib.vetrio_compose.restype = c.c_bool
    return lib


def compose(layers, size, appearance):
    roles = {"flat": 0, "glass": 1, "frost": 2, "satin": 3}
    if not 1 <= size <= 2048 or not 1 <= len(layers) <= 16 or appearance not in ("default", "dark"):
        raise ValueError("Invalid composition")
    length = size * size * 4
    if any(role not in roles or len(data) != length for role, data in layers):
        raise ValueError("Invalid stock layer")
    array = (_Layer * len(layers))(*(_Layer(data, roles[role]) for role, data in layers))
    result = c.create_string_buffer(length)
    if not library().vetrio_compose(array, len(array), size, appearance == "dark", result):
        raise ValueError("Failed to composite stock layers")
    return result.raw
