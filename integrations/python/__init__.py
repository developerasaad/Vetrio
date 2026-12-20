# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Thin bindings for the public Vetrio ABI."""

import ctypes as c
import os
from functools import lru_cache
from pathlib import Path

U = c.c_uint32


class Source(c.Structure):
    _fields_ = [("data", c.c_char_p), ("bytes", c.c_size_t), ("format", U),
                ("width", U), ("height", U), ("stride", U)]


class Layer(c.Structure):
    _fields_ = [("source", Source), ("material", U)]


class Image(c.Structure):
    _fields_ = [("data", c.c_void_p), ("width", U), ("height", U),
                ("stride", U), ("treated", U)]


@lru_cache(maxsize=1)
def library():
    path = Path(__file__).resolve().parents[2] / "build/libvetrio.so"
    lib = c.CDLL(os.getenv("VETRIO_LIBRARY", str(path) if path.exists() else "libvetrio.so.1"))
    ptr = c.c_void_p
    for name, result, args in (
        ("get_design_hash", c.c_char_p, []), ("get_abi_version", U, []), ("get_version", c.c_char_p, []),
        ("context_create", ptr, [U]), ("context_destroy", None, [ptr]),
        ("image_free", None, [c.POINTER(Image)]),
        ("adapt_image", c.c_int, [ptr, c.POINTER(Source), U, U, c.POINTER(Image)]),
        ("render_layers", c.c_int, [ptr, c.POINTER(Layer), U, U, U, c.POINTER(Image)]),
    ):
        func = getattr(lib, "vetrio_" + name)
        func.argtypes, func.restype = args, result
    if lib.vetrio_get_abi_version() != 1:
        raise RuntimeError("Vetrio ABI 1 required")
    return lib


def _call(function, args, size, appearance):
    if not 1 <= size <= 2048 or appearance not in ("default", "dark"):
        raise ValueError("Invalid dimensions or appearance")
    lib = library()
    ctx = lib.vetrio_context_create(1)
    if not ctx:
        raise MemoryError("Vetrio context allocation failed")
    out = Image()
    try:
        status = function(ctx, *args, size, appearance == "dark", c.byref(out))
        if status:
            raise ValueError(f"Vetrio processing error {status}")
        return c.string_at(out.data, out.stride * out.height), bool(out.treated)
    finally:
        lib.vetrio_image_free(c.byref(out))
        lib.vetrio_context_destroy(ctx)


def adapt(data: bytes, size: int, appearance="default"):
    """Return straight RGBA8 bytes and whether an optical change was made."""
    source = Source(data, len(data), 1 if data.startswith(b"\x89PNG") else 2)
    return _call(library().vetrio_adapt_image, (c.byref(source),), size, appearance)


def compose(layers, size, appearance):
    roles = {"flat": 0, "glass": 1, "frost": 2, "satin": 3}
    array = (Layer * len(layers))(*(Layer(Source(data, len(data), 1), roles[role])
                                     for role, data in layers))
    return _call(library().vetrio_render_layers, (array, len(array)), size, appearance)[0]
