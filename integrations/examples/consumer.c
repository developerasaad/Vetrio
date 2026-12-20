// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#include <vetrio/vetrio.h>
#include <string.h>

int main(void) {
    uint8_t ink[] = {15, 32, 56, 255};
    vetrio_source source = {ink, sizeof ink, VETRIO_RGBA, 1, 1, 4};
    vetrio_image image = {0};
    vetrio_context *ctx = vetrio_context_create(VETRIO_ABI);
    int status = vetrio_adapt_image(ctx, &source, 1, VETRIO_DEFAULT, &image);
    int failed = status || !image.data || memcmp(image.data, ink, 4);
    vetrio_image_free(&image);
    vetrio_context_destroy(ctx);
    return failed;
}
