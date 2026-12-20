// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#include "internal.hpp"
#include "light.hpp"
#include <opencv2/imgproc.hpp>
#include <array>
#include <cmath>
#include <memory>

struct vetrio_context {
    std::array<float, 256> linear{};
    vetrio_context() {
        for (int i = 0; i < 256; ++i) {
            float v = i / 255.f;
            linear[i] = v <= .04045f ? v / 12.92f : std::pow((v + .055f) / 1.055f, 2.4f);
        }
    }
};

namespace {
using Pixel = cv::Vec4b;
using Plane = cv::Mat_<Pixel>;
using Field = cv::Mat1f;

struct Edge {
    Field distance, dx, dy;
    float width;
    explicit Edge(const Plane &im) : width(std::max(1.2f, im.rows * light::width / 256)) {
        cv::Mat alpha, mask;
        cv::extractChannel(im, alpha, 3);
        cv::copyMakeBorder(alpha > 96, mask, 1, 1, 1, 1, cv::BORDER_CONSTANT, 0);
        cv::distanceTransform(mask, distance, cv::DIST_L2, 5);
        cv::GaussianBlur(distance, distance, {3, 3}, .7);
        cv::Sobel(distance, dx, CV_32F, 1, 0, 3, -.125);
        cv::Sobel(distance, dy, CV_32F, 0, 1, 3, -.125);
    }
    float reflection(int x, int y, float &nx, float &ny) const {
        float d = distance(y + 1, x + 1);
        if (d < .25f || d > width + 1)
            return 0;
        nx = dx(y + 1, x + 1);
        ny = dy(y + 1, x + 1);
        float norm = std::sqrt(nx * nx + ny * ny);
        if (norm < .35f)
            return 0;
        nx /= norm;
        ny /= norm;
        float key = nx * light::x + ny * light::y;
        float t = std::clamp(1 - (d - .7f) / width, 0.f, 1.f);
        return t * t * (.12f + std::max(key, -key * light::bounce));
    }
};

bool adapt(Plane &im, float strength) {
    if (im.rows < 32)
        return false;
    cv::Mat alpha;
    cv::extractChannel(im, alpha, 3);
    if (cv::countNonZero(alpha < 32) < int(im.total() / 100))
        return false;
    Edge edge(im);
    Plane source = im.clone();
    int eligible = 0, complex = 0, changed = 0;
    for (int y = 0; y < im.rows; ++y)
        for (int x = 0; x < im.cols; ++x) {
            auto &p = im(y, x);
            if (p[3] < 230)
                continue;
            float nx, ny;
            float shine = edge.reflection(x, y, nx, ny);
            if (shine == 0)
                continue;
            ++eligible;
            // A narrow stroke, internal border or existing highlight must survive intact.
            int span = std::max(3, cvRound(edge.width * 1.6f));
            bool uniform = true;
            for (int i = 1; i <= span; ++i) {
                int u = cvRound(x - i * nx), v = cvRound(y - i * ny);
                if (u < 0 || v < 0 || u >= im.cols || v >= im.rows ||
                    edge.distance(v + 1, u + 1) < i * .75f) {
                    uniform = false;
                    break;
                }
                auto q = source(v, u);
                if (q[3] < 230 ||
                    std::max({abs(p[0] - q[0]), abs(p[1] - q[1]), abs(p[2] - q[2])}) > 12) {
                    uniform = false;
                    break;
                }
            }
            if (!uniform) {
                ++complex;
                continue;
            }
            // A bounded neutral lift preserves channel differences and exact alpha.
            int lift = std::min(255 - std::max({p[0], p[1], p[2]}), cvRound(shine * strength * 44));
            if (lift > 0) {
                ++changed;
                for (int c = 0; c < 3; ++c)
                    p[c] += lift;
            }
        }
    if (complex * 2 > eligible || changed < im.rows / 3) {
        im = source;
        return false;
    }
    return true;
}

uint8_t encode(float v) {
    v = std::clamp(v, 0.f, 1.f);
    return cv::saturate_cast<uint8_t>(
        255 * (v <= .0031308f ? 12.92f * v : 1.055f * std::pow(v, 1 / 2.4f) - .055f));
}

void composite(const vetrio_context &ctx, Plane &dst, const Plane &src, unsigned material,
               float strength) {
    const bool glass = material == VETRIO_GLASS || material == VETRIO_FROST;
    std::unique_ptr<Edge> edge;
    Plane lower;
    Field shadow;
    if (material != VETRIO_FLAT && src.rows >= 24) {
        edge = std::make_unique<Edge>(src);
        if (glass) {
            lower = dst.clone();
            cv::Mat alpha;
            cv::extractChannel(src, alpha, 3);
            alpha.convertTo(shadow, CV_32F, 1. / 255);
            cv::GaussianBlur(shadow, shadow, {}, edge->width * .8);
        }
    }
    for (int y = 0; y < src.rows; ++y)
        for (int x = 0; x < src.cols; ++x) {
            Pixel p = src(y, x), &q = dst(y, x);
            float a = p[3] / 255.f, b = q[3] / 255.f;
            float shade = 0;
            if (!shadow.empty() && b > 0)
                shade = .14f * shadow(std::max(0, y - cvRound(edge->width)), x) * (1 - a);
            if (!a && shade == 0)
                continue;
            float nx = 0, ny = 0;
            float spec = edge ? edge->reflection(x, y, nx, ny) * strength : 0;
            if (material == VETRIO_SATIN)
                spec *= .42f;
            float alpha = a + b * (1 - a);
            if (alpha == 0)
                continue;
            Pixel behind = q;
            if (glass && spec > 0 && b == 1 && a < 1) {
                float shift = light::displacement * src.rows / 256;
                auto sample = lower(std::clamp(cvRound(y - ny * shift), 0, src.rows - 1),
                                    std::clamp(cvRound(x - nx * shift), 0, src.cols - 1));
                if (sample[3] == 255)
                    behind = sample;
            }
            for (int c = 0; c < 3; ++c) {
                float base = ctx.linear[behind[c]];
                if (material == VETRIO_FROST && !lower.empty() && a > 0 && a < 1 && b == 1) {
                    int r = std::max(1, cvRound(edge->width * .65f));
                    float sum = base, weight = 1;
                    for (int j : {-r, r})
                        for (int i : {-r, r}) {
                            auto s = lower(std::clamp(y + j, 0, src.rows - 1),
                                           std::clamp(x + i, 0, src.cols - 1));
                            if (s[3] == 255) {
                                sum += ctx.linear[s[c]];
                                ++weight;
                            }
                        }
                    base = sum / weight;
                }
                float lit = ctx.linear[p[c]] + (1 - ctx.linear[p[c]]) * spec;
                q[c] = encode((lit * a + base * b * (1 - a) * (1 - shade)) / alpha);
            }
            q[3] = cv::saturate_cast<uint8_t>(255 * alpha);
        }
}

int render(const vetrio_context *ctx, const vetrio_layer *layers, unsigned count, unsigned size,
           unsigned mode, vetrio_image *out, bool adaptive) noexcept {
    if (!ctx || !layers || !count || !size || mode > 1 || !out || out->data)
        return VETRIO_INVALID;
    if (size > vetrio::max_size || count > 16 || uint64_t(size) * size * count > 33554432)
        return VETRIO_LIMIT;
    try {
        Plane canvas(size, size, Pixel::all(0));
        bool treated = false;
        float strength = light::strength * (mode == VETRIO_DARK ? .72f : 1.f);
        for (unsigned i = 0; i < count; ++i) {
            const auto &layer = layers[i];
            if (layer.material > VETRIO_SATIN)
                return VETRIO_INVALID;
            Plane image = vetrio::decode(layer.source, size);
            if (adaptive) {
                canvas = image;
                treated = adapt(canvas, strength);
            } else if (!i && layer.material == VETRIO_FLAT)
                canvas = image;
            else {
                composite(*ctx, canvas, image, layer.material, strength);
                treated |= layer.material != VETRIO_FLAT && size >= 24;
            }
        }
        size_t n = canvas.total() * 4;
        auto data = std::make_unique<uint8_t[]>(n);
        memcpy(data.get(), canvas.data, n);
        *out = {data.release(), size, size, size * 4, treated};
        return VETRIO_OK;
    } catch (const vetrio::Failure &e) {
        return e.status;
    } catch (...) {
        return VETRIO_INTERNAL;
    }
}
} // namespace

uint32_t vetrio_get_abi_version() { return VETRIO_ABI; }
const char *vetrio_get_design_hash() { return light::digest; }
const char *vetrio_get_version() { return "1.0.0"; }
vetrio_context *vetrio_context_create(uint32_t abi) {
    return abi == VETRIO_ABI ? new (std::nothrow) vetrio_context : nullptr;
}
void vetrio_context_destroy(vetrio_context *ctx) { delete ctx; }
void vetrio_image_free(vetrio_image *im) {
    if (im) {
        delete[] im->data;
        *im = {};
    }
}
int vetrio_adapt_image(const vetrio_context *ctx, const vetrio_source *src, uint32_t size,
                       uint32_t mode, vetrio_image *out) {
    if (!src)
        return VETRIO_INVALID;
    vetrio_layer layer{*src, VETRIO_FLAT};
    return render(ctx, &layer, 1, size, mode, out, true);
}
int vetrio_render_layers(const vetrio_context *ctx, const vetrio_layer *layers, uint32_t count,
                         uint32_t size, uint32_t mode, vetrio_image *out) {
    return render(ctx, layers, count, size, mode, out, false);
}
