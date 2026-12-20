// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#include "vetrio/vetrio.h"
#include <vector>
#include <cstring>
#include <future>
#include <cstdio>

#define CHECK(x)                                                                                   \
    do {                                                                                           \
        if (!(x)) {                                                                                \
            std::fprintf(stderr, "failure at %d\n", __LINE__);                                     \
            return 1;                                                                              \
        }                                                                                          \
    } while (0)

int main() {
    auto ctx = vetrio_context_create(1);
    CHECK(ctx && !vetrio_context_create(2) && vetrio_get_abi_version() == 1);
    std::vector<uint8_t> data(64 * 260);
    for (int y = 8; y < 56; ++y)
        for (int x = 8; x < 56; ++x) {
            auto p = data.data() + y * 260 + 4 * x;
            p[0] = 45;
            p[1] = 92;
            p[2] = 171;
            p[3] = 255;
        }
    vetrio_source src{data.data(), data.size(), VETRIO_RGBA, 64, 64, 260};
    auto test = [&] {
        vetrio_image out{};
        CHECK(!vetrio_adapt_image(ctx, &src, 64, 0, &out) && out.treated);
        for (int i = 0; i < 4096; ++i) {
            auto p = src.data + (i / 64) * 260 + 4 * (i % 64);
            auto q = out.data + i * 4;
            CHECK(p[3] == q[3] && abs(p[0] - q[0]) <= 16 && p[1] - p[0] == q[1] - q[0]);
        }
        CHECK(vetrio_adapt_image(ctx, &src, 64, 0, &out) == VETRIO_INVALID);
        vetrio_image_free(&out);
        vetrio_image_free(&out);
        return 0;
    };
    auto other = std::async(std::launch::async, test);
    CHECK(!test() && !other.get());
    vetrio_image out{};
    CHECK(vetrio_adapt_image(ctx, &src, 4096, 0, &out) == VETRIO_LIMIT);
    CHECK(vetrio_adapt_image(ctx, nullptr, 32, 0, &out) == VETRIO_INVALID);
    CHECK(vetrio_adapt_image(ctx, &src, 32, 9, &out) == VETRIO_INVALID);
    src.bytes = 128;
    CHECK(vetrio_adapt_image(ctx, &src, 32, 0, &out) == VETRIO_INVALID);
    src.bytes = data.size();
    vetrio_layer layers[] = {{src, VETRIO_FLAT}, {src, VETRIO_GLASS}};
    CHECK(!vetrio_render_layers(ctx, layers, 2, 64, 0, &out));
    CHECK(out.data[4 * (8 * 64 + 32)] > 45 && out.data[4 * (32 * 64 + 32)] == 45);
    vetrio_image_free(&out);
    const char bad[] = "<svg><image href='file:///tmp/x'/></svg>";
    vetrio_source invalid{
        reinterpret_cast<const uint8_t *>(bad), sizeof(bad) - 1, VETRIO_SVG, 0, 0, 0};
    CHECK(vetrio_adapt_image(ctx, &invalid, 64, 0, &out) == VETRIO_DECODE);
    invalid.format = VETRIO_PNG;
    CHECK(vetrio_adapt_image(ctx, &invalid, 64, 0, &out) == VETRIO_DECODE);
    vetrio_context_destroy(ctx);
}
