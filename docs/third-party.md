<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Adapting installed icons

Resolve the application's own icon first. Prefer its official Dark source
when available. Supply the current SVG, PNG or decoded RGBA to
[`vetrio_adapt_image`](api.md). Keep the source immutable and use the
returned pixels in the host cache. On failure display the original.

The current pass estimates normals from alpha contours. It samples inward
to identify broad, locally uniform surfaces. A bounded neutral lift follows
the overhead light. It leaves alpha and channel differences unchanged.
Fine lines, uncertain gradients and existing high-contrast rims can make
a region ineligible. Small icons below 32 px and nearly opaque canvases
pass through. Default and Dark may match.

This heuristic cannot identify a trademark, infer permission or recover hidden
layers. Use the original when the treatment is unsuitable. Avoid processing
the result a second time. Keep embedded backgrounds, colour relationships
and negative space. Never download replacement artwork or synthesize a tile.

The Python binding exposes `adapt(data, size, appearance)` in
`integrations.python`. It accepts encoded PNG or supported SVG and returns
RGBA bytes and a boolean. Set `VETRIO_LIBRARY` to an absolute library path
to override local build discovery. For example, in a checkout with a native build

```python
from pathlib import Path
from integrations.python import adapt

pixels, treated = adapt(Path("tests/fixtures/chromium/upstream.svg").read_bytes(), 128)
```

Rights for any artwork that enters the repository require a separate
[review](licensing.md). Test fixtures retain authentic notices and checksums.
The stock catalogue contains no branded aliases or wrappers.
