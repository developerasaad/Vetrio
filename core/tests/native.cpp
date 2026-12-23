// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#include "../src/export.hpp"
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
    std::vector<uint8_t> data(64 * 64 * 4);
    for (int y = 8; y < 56; ++y)
        for (int x = 8; x < 56; ++x) {
            auto p = data.data() + (y * 64 + x) * 4;
            p[0] = 45;
            p[1] = 92;
            p[2] = 171;
            p[3] = 255;
        }
    const auto original = data;
    Layer layers[] = {{data.data(), VETRIO_FLAT}, {data.data(), VETRIO_GLASS}};
    auto test = [&] {
        std::vector<uint8_t> out(data.size());
        CHECK(vetrio_compose(layers, 1, 64, 0, out.data()) && out == data);
        CHECK(vetrio_compose(layers, 2, 64, 0, out.data()));
        CHECK(out[4 * (8 * 64 + 32)] > 45 && out[4 * (32 * 64 + 32)] == 45);
        auto light = out;
        CHECK(vetrio_compose(layers, 2, 64, 1, out.data()) && out != light);
        return 0;
    };
    auto other = std::async(std::launch::async, test);
    CHECK(!test() && !other.get() && data == original);
    std::vector<uint8_t> out(data.size());
    CHECK(!vetrio_compose(nullptr, 1, 64, 0, out.data()));
    CHECK(!vetrio_compose(layers, 17, 64, 0, out.data()));
    CHECK(!vetrio_compose(layers, 2, 4096, 0, out.data()));
    CHECK(!vetrio_compose(layers, 2, 64, 2, out.data()));
    CHECK(!vetrio_compose(layers, 2, 64, 0, nullptr));
    layers[0].material = 99;
    CHECK(!vetrio_compose(layers, 1, 64, 0, out.data()));
}
