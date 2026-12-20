// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#ifndef VETRIO_H
#define VETRIO_H
#include <stdint.h>
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif
#define VETRIO_API __attribute__((visibility("default")))
#define VETRIO_ABI 1u
typedef struct vetrio_context vetrio_context;
enum { VETRIO_OK, VETRIO_INVALID, VETRIO_LIMIT, VETRIO_DECODE, VETRIO_INTERNAL };
enum { VETRIO_DEFAULT, VETRIO_DARK };
enum { VETRIO_RGBA, VETRIO_PNG, VETRIO_SVG };
enum { VETRIO_FLAT, VETRIO_GLASS, VETRIO_FROST, VETRIO_SATIN };
typedef struct {
    const uint8_t *data;
    size_t bytes;
    uint32_t format, width, height, stride;
} vetrio_source;
typedef struct {
    vetrio_source source;
    uint32_t material;
} vetrio_layer;
typedef struct {
    uint8_t *data;
    uint32_t width, height, stride, treated;
} vetrio_image;
VETRIO_API uint32_t vetrio_get_abi_version(void);
VETRIO_API const char *vetrio_get_version(void);
VETRIO_API const char *vetrio_get_design_hash(void);
VETRIO_API vetrio_context *vetrio_context_create(uint32_t abi);
VETRIO_API void vetrio_context_destroy(vetrio_context *context);
/* Borrow straight sRGB RGBA8 or encoded bytes. Zero-initialize output before use.
   Encoded sources use zero width, height and stride. Size is in physical pixels. */
VETRIO_API int vetrio_adapt_image(const vetrio_context *, const vetrio_source *, uint32_t size,
                                  uint32_t appearance, vetrio_image *);
VETRIO_API int vetrio_render_layers(const vetrio_context *, const vetrio_layer *, uint32_t count,
                                    uint32_t size, uint32_t appearance, vetrio_image *);
VETRIO_API void vetrio_image_free(vetrio_image *image);
#ifdef __cplusplus
}
#endif
#endif
