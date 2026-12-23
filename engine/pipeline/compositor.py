# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Offline linear-light composition of authored RGBA layers."""

import cv2
import numpy as np

# Parallelism belongs to the export workers. Use the same OpenCV kernels
# in headless wheels and distribution builds.
cv2.setNumThreads(1)
cv2.ipp.setUseIPP(False)


def _linear_table():
    v = np.arange(256, dtype=np.float32) / 255
    return np.where(v <= .04045, v / 12.92,
                    np.power(((v + .055) / 1.055).astype(np.float64), np.float32(2.4)).astype(np.float32))


_LINEAR = _linear_table()


def _encode(v):
    v = np.clip(v, 0, 1)
    # Round the power once to single precision before the sRGB scale.
    power = np.power(v.astype(np.float64), np.float32(1) / np.float32(2.4)).astype(np.float32)
    return np.rint(255 * np.where(v <= .0031308, 12.92 * v, 1.055 * power - .055)).astype(np.uint8)


def _reflection(alpha, width, light, optics):
    mask = np.pad((alpha > 96).astype(np.uint8), 1)
    distance = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    distance = cv2.GaussianBlur(distance, (3, 3), .7)
    dx = cv2.Sobel(distance, cv2.CV_32F, 1, 0, scale=-.125)[1:-1, 1:-1]
    dy = cv2.Sobel(distance, cv2.CV_32F, 0, 1, scale=-.125)[1:-1, 1:-1]
    d = distance[1:-1, 1:-1]
    norm = np.sqrt(dx * dx + dy * dy)
    valid = (norm >= .35) & (d >= .25) & (d <= width + 1)
    norm[~valid] = 1
    nx, ny = dx / norm, dy / norm
    key = nx * light["vectorX"] + ny * light["vectorY"]
    t = np.clip(1 - (d - .7) / width, 0, 1)
    t[~valid] = 0
    return t * t * (.12 + np.maximum(key, -key * optics["bounce"])), nx, ny


def _backdrop(dst, a, b, spec, nx, ny, width, shift, frost):
    size = len(dst)
    base = _LINEAR[dst[..., :3]]
    translucent = (b == 1) & (a < 1)
    y, x = np.nonzero(translucent & (spec > 0))
    sy = np.rint(y.astype(np.float32) - ny[y, x] * shift).astype(int)
    sx = np.rint(x.astype(np.float32) - nx[y, x] * shift).astype(int)
    sample = dst[sy.clip(0, size - 1), sx.clip(0, size - 1)]
    opaque = sample[:, 3] == 255
    base[y[opaque], x[opaque]] = _LINEAR[sample[opaque, :3]]
    if frost:
        y, x = np.nonzero(translucent & (a > 0))
        radius = max(1, round(width * .65))
        total = base[y, x]
        weight = np.ones((len(y), 1), dtype=np.float32)
        for j in (-radius, radius):
            for i in (-radius, radius):
                sample = dst[(y + j).clip(0, size - 1), (x + i).clip(0, size - 1)]
                opaque = sample[:, 3] == 255
                total[opaque] += _LINEAR[sample[opaque, :3]]
                weight[opaque] += 1
        base[y, x] = total / weight
    return base


def _blend(dst, src, material, lighting, strength):
    size = len(src)
    a = src[..., 3].astype(np.float32) / 255
    b = dst[..., 3].astype(np.float32) / 255
    spec = np.zeros_like(a)
    shade = np.zeros_like(a)
    base = None
    if material != "flat" and size >= 24:
        optics = lighting["optics"]
        width = max(np.float32(1.2), size * np.float32(optics["width"]) / 256)
        spec, nx, ny = _reflection(src[..., 3], width, lighting["keyLight"], optics)
        spec *= strength
        if material == "satin":
            spec *= .42
        else:
            shadow = src[..., 3].astype(np.float32) * np.float32(1 / 255)
            shadow = cv2.GaussianBlur(shadow, (0, 0), float(width) * .8)
            rows = np.maximum(0, np.arange(size) - round(width))
            shade = .14 * shadow[rows] * (1 - a)
            shade[b == 0] = 0
            shift = np.float32(optics["displacement"]) * size / 256
            base = _backdrop(dst, a, b, spec, nx, ny, width, shift, material == "frost")
    if base is None:
        base = _LINEAR[dst[..., :3]]

    alpha = a + b * (1 - a)
    active = (a > 0) | (shade > 0)
    foreground = _LINEAR[src[active, :3]]
    lit = foreground + (1 - foreground) * spec[active, None]
    lower = base[active] * b[active, None] * (1 - a[active, None]) * (1 - shade[active, None])
    dst[active, :3] = _encode((lit * a[active, None] + lower) / alpha[active, None])
    dst[active, 3] = np.rint(255 * alpha[active]).astype(np.uint8)


def compose(layers, size, appearance, lighting):
    """Return straight-alpha RGBA8 bytes for one square stock selection."""
    if (not 1 <= size <= 2048 or not 1 <= len(layers) <= 16
            or size * size * len(layers) > 33554432 or appearance not in ("default", "dark")):
        raise ValueError("Invalid composition")
    strength = np.float32(lighting["optics"]["strength"])
    if appearance == "dark":
        strength *= np.float32(.72)
    canvas = np.zeros((size, size, 4), dtype=np.uint8)
    for index, (role, data) in enumerate(layers):
        if role not in ("flat", "glass", "frost", "satin") or len(data) != size * size * 4:
            raise ValueError("Invalid stock layer")
        src = np.frombuffer(data, dtype=np.uint8).reshape(canvas.shape)
        if index == 0 and role == "flat":
            canvas[:] = src
        else:
            _blend(canvas, src, role, lighting, strength)
    return canvas.tobytes()
