// Copyright (c) 2026 Asaad Khan
// Author: Asaad Khan
// SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
#include "internal.hpp"
#include <lcms2.h>
#include <librsvg/rsvg.h>
#include <libxml/parser.h>
#include <png.h>
#include <opencv2/imgproc.hpp>
#include <memory>
#include <string_view>

namespace vetrio {
namespace {
using namespace std::literals;
struct Reader {
    const uint8_t *data;
    size_t remaining;
};

void read_bytes(png_structp png, png_bytep dst, png_size_t n) {
    auto &r = *static_cast<Reader *>(png_get_io_ptr(png));
    if (n > r.remaining)
        png_error(png, "truncated input");
    memcpy(dst, r.data, n);
    r.remaining -= n;
    r.data += n;
}

struct Png {
    png_structp p = png_create_read_struct(PNG_LIBPNG_VER_STRING, nullptr, nullptr, nullptr);
    png_infop info = p ? png_create_info_struct(p) : nullptr;
    ~Png() { png_destroy_read_struct(&p, &info, nullptr); }
};

cv::Mat png_image_data(Reader r) {
    Png decoder;
    auto p = decoder.p;
    auto info = decoder.info;
    if (!info)
        throw Failure{VETRIO_INTERNAL};
    auto decoded = std::make_unique<cv::Mat>();
    auto &result = *decoded;
    // Keep mutable pixel storage outside the libpng error jump.
    if (setjmp(png_jmpbuf(p)))
        throw Failure{VETRIO_DECODE};
    png_set_read_fn(p, &r, read_bytes);
    png_set_user_limits(p, max_size, max_size);
    png_set_chunk_malloc_max(p, 1024 * 1024);
    png_set_chunk_cache_max(p, 64);
    png_read_info(p, info);
    unsigned w = png_get_image_width(p, info), h = png_get_image_height(p, info);
    int type = png_get_color_type(p, info);
    if (type == PNG_COLOR_TYPE_PALETTE)
        png_set_palette_to_rgb(p);
    if (type == PNG_COLOR_TYPE_GRAY)
        png_set_expand_gray_1_2_4_to_8(p);
    if (!(type & PNG_COLOR_MASK_COLOR))
        png_set_gray_to_rgb(p);
    if (png_get_bit_depth(p, info) == 16)
        png_set_strip_16(p);
    if (png_get_valid(p, info, PNG_INFO_tRNS))
        png_set_tRNS_to_alpha(p);
    else if (!(type & PNG_COLOR_MASK_ALPHA))
        png_set_add_alpha(p, 255, PNG_FILLER_AFTER);
    int passes = png_set_interlace_handling(p);
    png_read_update_info(p, info);
    if (png_get_rowbytes(p, info) != 4 * w)
        throw Failure{VETRIO_DECODE};
    result.create(h, w, CV_8UC4);
    for (int pass = 0; pass < passes; ++pass)
        for (unsigned y = 0; y < h; ++y)
            png_read_row(p, result.ptr(y), nullptr);
    png_read_end(p, nullptr);
    png_charp name;
    png_bytep bytes;
    png_uint_32 length;
    int compression;
    if (png_get_iCCP(p, info, &name, &compression, &bytes, &length)) {
        auto src = cmsOpenProfileFromMem(bytes, length);
        auto dst = cmsCreate_sRGBProfile();
        auto transform = src && dst
                             ? cmsCreateTransform(src, TYPE_RGBA_8, dst, TYPE_RGBA_8,
                                                  INTENT_RELATIVE_COLORIMETRIC, cmsFLAGS_COPY_ALPHA)
                             : nullptr;
        if (src)
            cmsCloseProfile(src);
        if (dst)
            cmsCloseProfile(dst);
        if (!transform)
            throw Failure{VETRIO_DECODE};
        cmsDoTransform(transform, result.data, result.data, w * h);
        cmsDeleteTransform(transform);
    }
    return result;
}

void inspect(xmlNode *node, unsigned depth, unsigned &count) {
    if (depth > 32)
        throw Failure{VETRIO_LIMIT};
    constexpr auto tags = " svg g defs path circle rect ellipse polygon polyline line "
                          "linearGradient radialGradient stop clipPath title desc "sv;
    for (; node; node = node->next) {
        if (++count > 4096)
            throw Failure{VETRIO_LIMIT};
        if (node->type == XML_TEXT_NODE || node->type == XML_COMMENT_NODE)
            continue;
        if (node->type != XML_ELEMENT_NODE || !node->name)
            throw Failure{VETRIO_DECODE};
        std::string tag(reinterpret_cast<const char *>(node->name));
        if (tags.find(" " + tag + " ") == tags.npos)
            throw Failure{VETRIO_DECODE};
        for (auto a = node->properties; a; a = a->next) {
            std::string_view key(reinterpret_cast<const char *>(a->name));
            if (a->ns || key.starts_with("on") || key == "href" || key == "style")
                throw Failure{VETRIO_DECODE};
            for (auto n = a->children; n; n = n->next) {
                if (n->type != XML_TEXT_NODE || !n->content)
                    throw Failure{VETRIO_DECODE};
                std::string value(reinterpret_cast<const char *>(n->content));
                if (value.size() > 65536)
                    throw Failure{VETRIO_LIMIT};
                for (char &c : value)
                    c = g_ascii_tolower(c);
                if (value.find('\\') != value.npos ||
                    (value.find("url") != value.npos &&
                     !(value.starts_with("url(#") && value.find(')') == value.size() - 1 &&
                       value.find_first_not_of("abcdefghijklmnopqrstuvwxyz0123456789_.-", 5) ==
                           value.size() - 1)))
                    throw Failure{VETRIO_DECODE};
            }
        }
        inspect(node->children, depth + 1, count);
    }
}

cv::Mat svg(const vetrio_source &s, unsigned size) {
    std::string_view data(reinterpret_cast<const char *>(s.data), s.bytes);
    if (s.bytes > 512 * 1024)
        throw Failure{VETRIO_LIMIT};
    if (data.find("<!DOCTYPE") != data.npos || data.find("<!ENTITY") != data.npos ||
        data.find('\0') != data.npos ||
        data.find("<?", data.starts_with("<?xml ") ? 5 : 0) != data.npos)
        throw Failure{VETRIO_DECODE};
    std::unique_ptr<xmlDoc, decltype(&xmlFreeDoc)> doc(
        xmlReadMemory(data.data(), data.size(), nullptr, "UTF-8",
                      XML_PARSE_NONET | XML_PARSE_NOERROR | XML_PARSE_NOWARNING),
        xmlFreeDoc);
    if (!doc || doc->intSubset || doc->extSubset)
        throw Failure{VETRIO_DECODE};
    unsigned count = 0;
    inspect(doc->children, 0, count);
    auto root = xmlDocGetRootElement(doc.get());
    if (!root || !xmlStrEqual(root->name, BAD_CAST "svg"))
        throw Failure{VETRIO_DECODE};
    std::unique_ptr<RsvgHandle, decltype(&g_object_unref)> handle(
        rsvg_handle_new_from_data(s.data, s.bytes, nullptr), g_object_unref);
    if (!handle)
        throw Failure{VETRIO_DECODE};
    cv::Mat image = cv::Mat::zeros(size, size, CV_8UC4);
    std::unique_ptr<cairo_surface_t, decltype(&cairo_surface_destroy)> surface(
        cairo_image_surface_create_for_data(image.data, CAIRO_FORMAT_ARGB32, size, size, size * 4),
        cairo_surface_destroy);
    std::unique_ptr<cairo_t, decltype(&cairo_destroy)> ctx(cairo_create(surface.get()),
                                                           cairo_destroy);
    RsvgRectangle box{0, 0, double(size), double(size)};
    if (!rsvg_handle_render_document(handle.get(), ctx.get(), &box, nullptr) ||
        cairo_status(ctx.get()))
        throw Failure{VETRIO_DECODE};
    cairo_surface_flush(surface.get());
    for (auto &pixel : cv::Mat_<cv::Vec4b>(image)) {
        uint32_t argb;
        memcpy(&argb, pixel.val, 4);
        unsigned alpha = argb >> 24;
        if (alpha) {
            for (int c = 0; c < 3; ++c)
                pixel[c] =
                    std::min(255u, (((argb >> (16 - 8 * c)) & 255) * 255 + alpha / 2) / alpha);
            pixel[3] = alpha;
        }
    }
    return image;
}
} // namespace

cv::Mat decode(const vetrio_source &s, unsigned size) {
    if (!s.data || !s.bytes)
        throw Failure{VETRIO_INVALID};
    if (s.bytes > 32 * 1024 * 1024)
        throw Failure{VETRIO_LIMIT};
    cv::Mat im;
    if (s.format == VETRIO_RGBA) {
        if (s.width > max_size || s.height > max_size)
            throw Failure{VETRIO_LIMIT};
        if (!s.width || !s.height || s.stride < 4 * s.width ||
            uint64_t(s.height - 1) * s.stride + 4 * s.width > s.bytes)
            throw Failure{VETRIO_INVALID};
        im = cv::Mat(s.height, s.width, CV_8UC4, const_cast<uint8_t *>(s.data), s.stride);
    } else if (s.format == VETRIO_PNG)
        im = png_image_data({s.data, s.bytes});
    else if (s.format == VETRIO_SVG)
        return svg(s, size);
    else
        throw Failure{VETRIO_INVALID};
    if (im.rows == int(size) && im.cols == int(size))
        return im.clone();
    const double factor = double(size) / std::max(im.rows, im.cols);
    const int w = std::max(1, cvRound(im.cols * factor)),
              h = std::max(1, cvRound(im.rows * factor));
    cv::Mat tmp, resized, out = cv::Mat::zeros(size, size, CV_8UC4);
    cv::cvtColor(im, tmp, cv::COLOR_RGBA2mRGBA);
    cv::resize(tmp, resized, {w, h}, 0, 0, factor < 1 ? cv::INTER_AREA : cv::INTER_LINEAR);
    cv::cvtColor(resized, out(cv::Rect((size - w) / 2, (size - h) / 2, w, h)),
                 cv::COLOR_mRGBA2RGBA);
    return out;
}
} // namespace vetrio
