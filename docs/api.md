<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Embedding libvetrio

The [public header](../core/include/vetrio/vetrio.h) defines ABI 1.
Build the library using the [Debian prerequisites](../README.md#building-and-using-vetrio).
A C application needs the header and the shared library. The installed library
uses [system dependencies](dependencies.md) and contains its lighting constants.

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_LIBDIR=lib
cmake --build build --parallel
cmake --install build --prefix "$PWD/native"
cc integrations/examples/consumer.c -Inative/include -Lnative/lib -lvetrio -o consumer
LD_LIBRARY_PATH="$PWD/native/lib" ./consumer
```

## Calls and memory

Check `vetrio_get_abi_version()` and create a context with
`vetrio_context_create(VETRIO_ABI)`. A null pointer indicates an incompatible ABI
or allocation failure. Multiple calls may share an immutable context with separate
outputs. Finish all calls before `vetrio_context_destroy`.

Supply an immutable byte buffer and its actual length. For raw RGBA use straight
sRGB channels, eight bits per channel, top row first, with a positive byte stride
of at least four times width. For PNG or SVG set width, height and stride to zero.
Use `VETRIO_DEFAULT` or `VETRIO_DARK` and request a square size in physical
pixels. Rectangular raster data is fitted proportionally in transparent padding.

- `vetrio_adapt_image` takes one source. A successful output with `treated == 0`
  preserves the decoded artwork at the requested size. A value of one indicates
  that edge pixels changed.
- `vetrio_render_layers` takes up to 16 layers, back to front. Resolve colours and
  opacity for the selected appearance before passing them in. Flat layers retain
  their paint. Glass and frost use underlying pixels where available. Satin uses
  subdued reflection. Here `treated` indicates a requested optical pass at 24 px
  or larger. The API also accepts encoded inputs for individual layers.

Zero-initialize each output. On success use `image.data` for `stride * height`
bytes of RGBA8, then call `vetrio_image_free(&image)`. There is no input ownership
transfer. Never use the system allocator to free returned pixels. On error retain
the host artwork. Status values distinguish invalid arguments, resource limits,
unsupported or corrupt input and internal errors. C++ exceptions stay inside the library.

## Limits and caching

Dimensions range from 1 through 2048. A source may use up to 32 MiB, with a
512 KiB cap for SVG. The request budget is 33,554,432 output pixels summed
over layers. The decoder accepts static UTF-8 SVG with paths, basic shapes,
groups, gradients, local clip paths and presentation attributes. It rejects
scripts, images, text rendering, embedded styles, DTDs, external links, use
elements, excessive depth and more than 4,096 nodes. For richer artwork pass
the host's decoded RGBA instead. RGB ICC profiles in PNG use Little CMS.
Untagged buffers are interpreted as sRGB.

Keep decoding off the UI thread. Apply the host's isolation and time limits to
untrusted inputs. Cache by content, device pixels, appearance, `vetrio_get_version()`
and `vetrio_get_design_hash()` (SHA-256 of the compiled lighting file). Include
the ordered material list for layered requests. Evict old entries and keep the
original available on misses. No cache, resolver or service runs inside the library.
