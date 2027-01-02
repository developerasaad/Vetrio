<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Vetrio design system

This document describes the visual language of the Vetrio collection as it
exists in the repository today: the family structure, the construction
geometry, the material and lighting token system, and the appearance
profiles. The machine-readable definitions live in `design/`; this page is
the human-readable companion to them.

## Families

Ten families cover the 592 canonical concepts. Each family is defined in
`design/families/families.json` with a viewBox, nominal body and safe-content
rectangles, allowed appearances, default PNG export sizes and native
container support. Two family kinds drive different treatment in the
pipeline:

- **Illustrative families** (`application`, `settings`, `category`,
  `folder`, `document`, `device`, `system-object`) use full 256×256 canvases
  with rich materials. Applications, settings and categories share one
  continuous-curvature enclosure — a 208×208 rounded square centered in the
  canvas, defined once in `design/geometry/app-enclosure.svg` and referenced
  by every tile icon; the family `nominalBody` values must not drift from it.
  Folders are a 218×182 body with the family mark placed around (128, 148).
  Documents use a 168×216 sheet with a 44-unit fold.
- **Symbolic families** (`action`, `status`, `emblem`) are compact 24×24
  recolorable drawings, one clear silhouette per concept, with states and RTL
  flags declared per icon.

## Geometry

Shared construction geometry lives in `design/geometry/` as SVG fragments:
the application enclosure, the document sheet, the folder body, horizon
gradients for shared landscape scenes, and `optics.svg` for optical effects
on horizontal or vertical lines. Artwork references these fragments by local
id (`geometry/app-enclosure.svg#app-enclosure-shape`); the composer inlines
them as native paths at build time, so exported SVGs never contain external
references. Full-bleed paths are shaped to their visible edges so the
illustration stays inside its enclosure even where a renderer ignores
clipping.

## Materials and lighting

`design/tokens/materials.json` defines the material recipes — layered glass,
paper, titanium and related surfaces — with per-material specular treatment,
contact shadows and edge handling. `design/tokens/lighting.json` defines the
overhead key light with a slight left bias, and the local highlights follow
lenses, sheet edges, milled parts and translucent overlaps.
`design/tokens/palette.json` defines the color ramps and named colors. Icons
bind layers to these tokens in their descriptors; the composer resolves the
bindings and applies contact shadows and edge treatment by surface lightness
during composition, so no runtime or per-file styling is needed.

## Appearances

Default is the reference drawing. Start with the silhouette at 32 px, then
add the smallest detail that distinguishes the subject from its neighbours.
A drive uses a volume and a media mark. A router uses a signal over a base.
A document needs a fold and enough information to distinguish its file type.
Keep texture, fasteners, indicator arrays and fine labels out of the drawing
unless they carry that distinction.

Dark keeps the subject distinct from its background. Compare the two
appearances at the same size and check that small marks remain legible.
Where colour conveys a state, the shape should communicate it too.

For an authored gradient, set `data-role` on the gradient. For a solid fill
or stroke, set it on the shape. Dark adjusts the back plane (`field`),
overlapping glass (`pane`) and lettering (`paper-ink`) separately. Other
colours follow the general Dark adjustment. Authored opacity stays intact.
The compositor removes these annotations from exported SVGs.

### Upgrading to 1.9

Run a full build and replace the old output directory as a unit. A subset
build can leave obsolete files behind. Replace requests for Clear Light
with Default and Clear Dark with Dark. For a recolorable symbol, use its
Default SVG and set `currentColor` in the host. Requests for retired
appearances fail validation. States such as `weather-clear-night` still work.

## Optical sizes

Icons that need legibility at small sizes declare `opticalSizes.compact` in
their descriptor, pointing at a dedicated compact drawing (`compact.svg`).
Illustrative masters supply small PNG and native frames through 32 px.
For actions, 42 drawings have a separate compact master at 10, 12 and
14 px. Select it explicitly for small controls. Keep the standard master
above 14 px. Preserve the same center in both appearances.

Use filled silhouettes for transport controls, open frames for windows and
a clear gap around badges. Draw a slash through the subject with negative
space on both sides. Keep button fills, hover effects and glass in the host.
Compare controls together at their intended size. For example, check the
six screen capture actions in one row and distinguish a 10-second jump
from a track change without relying on the surrounding text.

## State and direction

A named state describes what the icon communicates. Appearance controls its
treatment. A disconnected network stays disconnected in Dark, and a full
Trash keeps its contents. Descriptors use layer visibility or element
attributes to express the differences. Each state must have a distinct
drawing at 24 px even when it shares the same colour as its neighbours.

Use the direction flag when the meaning changes with reading order. Reply
All and First Item mirror for RTL. Seek Forward, Rotate Left, Align Left and
the two explicit text-direction controls retain their physical directions.
Recolorable Default SVGs use `currentColor` for the main ink. A host can set
this colour when embedding the SVG inline.

## Coverage and compatibility

The collection's functional scope was established from pinned upstream
references — the Tilanux repository, Yaru, WhiteSur, Breeze, Papirus,
Adwaita, the Freedesktop icon naming specification and Shared MIME Info —
used strictly as non-visual metadata sources. `compatibility/inventory.json`
records the pinned snapshots, dispositions and canonical ids;
`compatibility/linux-names.json`, `mime-types.json` and
`tilanux-names.json` map external names to Vetrio canonical ids, and the
validator checks that every mapping target exists in the catalogue.

## Application identity

The desktop lays out installed icons independently. For original illustrations mark a
top-level painted SVG group or shape with `data-surface="glass"`, `"frost"`
or `"satin"` to request sampled optics in raster exports. Leave type,
small marks and foreground details on separate flat planes. The layer order
follows document order. The portable SVG omits these authoring attributes.

## Alignment

On the 256-unit grid, centre the folder mark near (128, 148) on the
front panel. Inspect the mark separately from the tab and back sheet.
Allow for the weight of asymmetric shapes such as the Music noteheads.

The empty and full Trash states share a body, shadow and rim. Draw the
papers above the rear wall and behind the front lip. Switching states
should change only the contents of the opening and the space above it.

## Provenance

Stock drawings declare `original`. Imported application artwork requires
[verified provenance and separate licensing](licensing.md).

## Files and physical objects

All 51 [documents](documents.md) use the same folded sheet. Place one illustration above
a short caption. The picture should distinguish related files on its own.
For example, CSV uses columns of values, Spreadsheet uses a green chart
and Database uses a cylinder. A disk image shows a disc inside the page,
while a virtual disk shows stacked volumes.

On the 256-unit canvas, centre the illustration near (128, 114). Leave the
44-unit fold clear. Centre the outlined caption at x = 128 with its top
at y = 185. Use the existing `paper-ink` role for the caption and any
graphite strokes that would disappear against Dark paper. Keep the type
name appropriate for every mapped format.

For 16–32 px, omit the caption and the illustration shadow. Enlarge the
subject and move its centre down to (128, 134). Simplify details that
merge at 16 px, such as the rows of values in CSV. Check both appearances
against the regular drawing at 48 px.

Keep media and hardware separate. The disc has a reflective recording
surface. The drive has a slot and a shallow recess. A disk image keeps
the folded sheet. Check a headset beside headphones, a modem beside
a router and a partition beside a whole volume at 24 px.

## Device construction

Use the [device guide](devices.md) and [lookup decisions](device-plan.md).
Choose a recognizable silhouette and one identifying feature. Compare
the processor with the layered GPU, the receiver with the USB drive and
the subwoofer with the two-driver speaker. Simplify repeated geometry in
the compact master and keep supports visible in both appearances.

## Folders

All 31 closed folders share the blue tab, front panel, exterior shadow
and removable paper-content layer in [folder-body.svg](../design/geometry/folder-body.svg).
Keep these surfaces together when changing the family. The plain folder
has no mark. Special folders use a recessed symbol on the same blue face.
Populated folders expose the two paper edges; empty folders hide both
sheets, showing the blue rear leaf without an added interior shadow.

Centre the symbol on the panel at (128, 148). The lower highlight is
offset by 1.8 units before the mark group scales. Keep the highlight
and ink paths aligned when editing a symbol. Review the opening and
the symbol at 24 px as well as 128 px on both backgrounds.

Use `svg/folder/music.svg` for Default and `svg/folder/music--dark.svg`
for Dark. The same suffix works for every folder. See the
[folder guide](folders.md) for open geometry and review sizes.

## Application categories

Use the shared 208-unit enclosure and a single clear mark. Keep small details
inside the silhouette. The paperclip identifies Accessories, the compass
identifies Engineering and the wrench identifies Utilities. Keep the
Internet globe simpler than the Network tile. In Dark, change the plate
colour while preserving the foreground geometry and its optical centre.
Review at 16 and 20 px before inspecting the larger exports.

Keep all nine squares in All Applications equal. The search lens belongs
to Launcher. Check Web Applications beside Internet at sidebar size so
the browser frame remains visible around the globe.

## System objects

Use a freestanding silhouette. Compare the circular User Identity
medallion with the Accounts tile and Home folder. Keep the gap between
the head and shoulders visible at 16 px in both appearances. Check the
[lookup names](coverage.md#system-objects) before adding another state.

## Settings

See [Settings and file emblems](settings-emblems.md) for the five new
preference tiles, file states and Linux names.

Settings tiles use the shared 208-unit enclosure. Centre a single
recognisable symbol on the 256-unit canvas. Keep the foreground bright
and use the background colour to group related functions. Reserve detail
for features that survive at sidebar size. Displays uses a sun, Menu Bar
uses two switches and Desktop & Dock uses a single inset bar. Keep
Network’s tilted globe distinct from the wired globe on VPN. Date & Time has two hands and an unmarked dial.

Check both appearances at 22 px alongside neighbouring pages. Compare
Sharing with Network, Software Update with General, and Dock with Menu
Bar. Verify the full drawing at 128 px before exporting.

## File emblems

Work on the 24-unit grid. Give the mark a circular backing to separate it
from a folder, document or thumbnail. Keep its silhouette readable at 12
and 16 px in both appearances. Use shape to distinguish related states.
For example, an exclamation point signals an error and a horizontal bar
signals denied access. Keep the backing inside the SVG so the host only
needs to place the overlay.

## Menu bar symbols

Use the [status guide](status.md) for reference drawings and small-size checks.

Draw on a 24-unit square and check the silhouette at 15 px. Reserve a
21 px wide slot for the battery. Center its square canvas at 21 px and
clip only the transparent vertical margins to the 15 px row. Keep the
stroke proportions intact. Use the standalone SVG for fractional scaling.

Use solid silhouettes for small subjects and negative space for internal
details. Cut out the area behind a slash or a badge so the panel can show
through. A hidden radio, a disconnected radio and an active connection
need distinct shapes or signal bands. The shell supplies the background.

Default symbols follow the host foreground where marked recolorable.
Warnings, unread dots, privacy indicators and power states preserve
their own colors. Supply a text alternative for the current state.

## Toolbar actions

See [Drawing toolbar actions](actions.md) for the twenty approved
references, optical corrections and export review.

Use the paired chevrons for physical directions. Use the directional
Back and Forward controls for history navigation. They mirror in RTL.
Copy shows two sheets. Paste places a sheet against a solid clipboard.
The stethoscope is the First Aid action in Disk Utility. The storage
device icon still represents the volume itself.

Keep the clear button inside the search field visually distinct from
Close. Use the compact source through 14 px where available. Give the
ten-second playback control at least 20 px when space allows.

Pair a shared outline with one distinguishing detail. Capture and Record
use a display, a window with a title bar, or a broken selection boundary.
A camera marks a still image. A solid disc marks a recording. The host
provides the button background and selected state.

Use the tray for transfers and the drive for storage. Save points into
the drive, Mount points out, and Save As adds a pencil. A clock inside a
returning arrow identifies a disk restore. Window restore uses two panes
and restoring a deleted file uses the trash can.

Mirror only the control's reading direction. Each ten-second seek control
has its own fixed arrow and an upright numeral.
The play triangle keeps its orientation. Reply and Forward Message use
filled arrows, while Undo and Redo use open strokes.
