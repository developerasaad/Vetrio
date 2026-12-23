// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#pragma once
#include <cstdint>

enum Material : uint32_t { VETRIO_FLAT, VETRIO_GLASS, VETRIO_FROST, VETRIO_SATIN };
struct Layer {
    const uint8_t *rgba;
    uint32_t material;
};

// The exporter owns all tightly packed, square RGBA8 planes and the output.
extern "C" {
__attribute__((visibility("default"))) const char *vetrio_get_design_hash();
__attribute__((visibility("default"))) bool vetrio_compose(const Layer *layers, uint32_t count,
    uint32_t size, uint32_t dark, uint8_t *output) noexcept;
}
