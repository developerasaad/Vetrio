<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->
# Drawing toolbar actions

An action tells someone what will happen when they press a control. Start
with the verb. In Files, **Show Info** needs an info sign. **Search** needs
a lens. Neither needs a drawing of the file. If the same command appears
in another window, use the same drawing.

[Visual system](design.md#toolbar-actions) · [Action expansion plan](action-plan.md) · [Coverage](coverage.md)

## What sets the style

Use the macOS Golden Gate toolbar study for the way a symbol sits among
its neighbours. A narrow chevron can occupy less horizontal space than a
sidebar. Both should feel equally deliberate at the same toolbar height.
Leave the space around the mark open. The host draws the button, glass,
hover, selection, focus and disabled treatment. A circle belongs in the
Clear Field symbol because it identifies that control. Adding a circle
behind every action would erase that distinction.

![Default toolbar examples](images/actions-default.png)
![Dark toolbar examples](images/actions-dark.png)

Read the [Golden Gate screenshots](https://www.macstories.net/stories/macos-27-golden-gate-the-macstories-public-beta-preview/)
for grouping and spacing. Compare the Finder and Notes examples in
[Apple’s toolbar guidance](https://developer.apple.com/design/human-interface-guidelines/toolbars)
before judging weight. A toolbar screenshot includes the host’s padding.
Its button size tells you little about the bounds of the path.

The [icon guide](https://developer.apple.com/design/human-interface-guidelines/icons),
[Disk Utility guide](https://support.apple.com/guide/disk-utility/repair-a-storage-device-dskutl1040/mac)
and [TV controls](https://support.apple.com/en-hk/guide/tvapp-mac/atv31d6caa7/mac)
help identify commands. These guides can span OS versions. Label the
version and source of any comparison you can verify. Mark an analogy
explicitly when no direct counterpart is documented. See the
[reference study](../plan/research/native-verification.md#second-toolbar-reference-study)
and [family review](../plan/research/native-verification.md#complete-action-family).

Draw original paths. Never extract or trace Apple symbols. Use Linux
catalogues to find names and missing operations only. Begin a new drawing
beside the closest Vetrio controls, with the Linux artwork out of view.

## The twenty reference drawings

These are the approved comparisons for the family. Check the descriptor
for compact artwork. The six Files references below extend this set.

| Compare these sources | What to preserve |
| --- | --- |
| [Left][l], [Right][r], [Back][b], [Forward][f] | One bend, rounded terminals, no shaft. Physical arrows stay put. History follows reading order. |
| [Refresh][re], [Search][s], [Clear Field][cf] | Leave air at the arrowhead and inside the lens. Clear Field has a cutout that must stay open beside Search. Compare with Close outside the field. |
| [Copy][co], [Paste][pa], [New Folder][nf], [Delete][d] | Overlap identifies Copy. The clip identifies Paste. Keep the plus clear of the folder edge and the lid distinct from the bin. |
| [Share][sh], [Sidebar][sb], [Settings][se], [More][mo], [Fullscreen][fs] | The arrow passes through an open rim. The divider carries Sidebar. Check the gaps between teeth, dots and opposing corners at actual size. |
| [Play][pl], [Pause][pu], [Back 10 seconds][te] | Solid transport marks balance each other. The number is essential to timed seeking. A continuous seek has no number. |
| [First Aid][fa] | A stethoscope identifies the operation even with no disk behind it. Use the same economy for new utilities. |

## Files references

Use the [six approved Files studies](action-plan.md#first-review) for
commands that share a container. Compare the original masters at 16 px.

| Source | Detail to keep |
| --- | --- |
| [Extract](../artwork/actions/extract/artwork.svg) | The arrow exits through the gap in the archive lid. Keep that gap open beside Upload. |
| [Connect to Server](../artwork/actions/connect-server/artwork.svg) | The arrow enters the lower bay. The compact version drops the indicator lights. |
| [Copy Path](../artwork/actions/copy-path/artwork.svg) | The slash sits on the front sheet. Keep space around both ends. |
| [Duplicate](../artwork/actions/duplicate/artwork.svg) | The plus belongs inside the new item. The rear frame stops short of it. |
| [Preview Pane](../artwork/actions/preview-pane/artwork.svg) | The larger pane carries the image. Retain the small peak when the rows disappear. |
| [Column View](../artwork/actions/view-columns/artwork.svg) | The narrow dividers give three equal columns. A single centred divider means Split. |

## Similar commands

For an explicit left or right sidebar, keep the divider on the named
edge in both reading directions. An expanding chevron points into the
content. A collapsing chevron points back towards the edge. Use the
directional Sidebar drawing when the host only offers a leading toggle.

For archives, keep the lid visible. Extract sends an arrow through it.
Mount places the archive above a drive. Preview opens a lens beside it.
A triangle above a bar already means Eject.

Use the prompt alone for Run Command and a framed prompt for Open
Terminal. Keep the mailing list rows beside the Reply arrow so the
recipient choice remains distinct from Reply All. At small sizes label
the power options explicitly, especially Hibernate and Hybrid Sleep.

## Draw at toolbar scale

1. Start in [the action family](../design/families/families.json) on a
   24 × 24 canvas. The nominal body and safe content start at (3, 3)
   and measure 18 × 18. Centre by eye beside the closest pair. A curved
   edge may need a little extra reach. Explain any overshoot in review.
2. Begin with a 1.9 unit stroke, round caps and joins. Align long edges
   first. Set the width by optical weight. Back uses 2.13, while Copy
   uses 1.65 for the sheets and 1.38 for a fold. Repeating the heavy
   stroke on all three contours would close the gaps.
3. Keep one cue that separates related commands. For Extract, try a
   mark leaving an archive. Hide the label and compare with Compress,
   Eject and Upload. If the mark reads as Upload, revisit the container
   before adding another badge. This is a design test for a proposal.
4. Use a single recolourable ink. Follow [Sidebar’s descriptor](../artwork/actions/sidebar/icon.json)
   and [source](../artwork/actions/sidebar/artwork.svg). Use `#1F2630` in
   source and preserve transparent holes. Default exports use
   `currentColor` and Dark uses `#E6ECF5`. The geometry is shared.
   Avoid painted white gaps, material layers, shadows, gradients, fonts,
   embedded images and per-appearance path edits.
5. At 12 px, remove incidental detail before shrinking a gap. Compare
   [compact Sidebar](../artwork/actions/sidebar/compact.svg) with the
   regular drawing. The rows disappear and the frame grows to 2.16.
   [Compact Copy](../artwork/actions/copy/compact.svg) drops the folds
   but keeps two sheets. Add `opticalSizes.compact` only when needed.
   Use it through 14 px where supplied and the regular master above 14.
6. Decide what RTL changes before drawing a pair. The exporter mirrors
   the entire directional group. Sidebar follows the leading edge.
   Physical Left, Play, rotation, explicit text directions and both timed
   seeks stay fixed. Draw the two seek arrows separately so the 10 stays
   readable. Allow 20 px or more for timed controls where possible.

## Review a change

Build the native core as described in [Contributing](../CONTRIBUTING.md).
For a focused inspection substitute the affected ID below. Use a fresh
output directory for each comparison.

```sh
vetrio list --family action
vetrio validate
python -m pytest -q engine/tests/python/test_pipeline.py -k 'action or contextual_glyph'
out=$(mktemp -d)
vetrio build action/sidebar --formats svg,png --out "$out/sidebar"
(cd "$out/sidebar" && sha256sum -c SUBSET-SHA256SUMS)
```

Review the exported SVG and PNG at 100% on both light and dark surfaces.
Put the command between two approved neighbours and its closest possible
confusion. Test 12, 16, 20 and 28 px. Inspect 10, 12 and 14 px for compact
masters and the transition to regular. Check both reading directions.
Reject a filled counter, touching strokes, a baseline jump, a lost cue,
a reversed physical command or a shift in weight between appearances.

For the review, give the command, consumer, proposed ID, nearest existing
IDs, the distinguishing feature and any optical exception. Show both
appearances side by side. State which sizes and directions you inspected
and which checks remain open. A passing build establishes file integrity.
Visual acceptance requires looking at each result.

After approval, follow [the pipeline](pipeline.md) for the full build and
[the action plan](action-plan.md#integration) for inventory and mapping
checks. Leave unrelated drawings untouched.

[l]: ../artwork/actions/chevron-left/artwork.svg
[r]: ../artwork/actions/chevron-right/artwork.svg
[b]: ../artwork/actions/back/artwork.svg
[f]: ../artwork/actions/forward/artwork.svg
[re]: ../artwork/actions/refresh/artwork.svg
[co]: ../artwork/actions/copy/artwork.svg
[pa]: ../artwork/actions/paste/artwork.svg
[nf]: ../artwork/actions/new-folder/artwork.svg
[d]: ../artwork/actions/delete/artwork.svg
[sh]: ../artwork/actions/share/artwork.svg
[s]: ../artwork/actions/search/artwork.svg
[cf]: ../artwork/actions/clear-field/artwork.svg
[sb]: ../artwork/actions/sidebar/artwork.svg
[se]: ../artwork/actions/settings/artwork.svg
[mo]: ../artwork/actions/more/artwork.svg
[pl]: ../artwork/actions/play/artwork.svg
[pu]: ../artwork/actions/pause/artwork.svg
[te]: ../artwork/actions/seek-backward-10/artwork.svg
[fs]: ../artwork/actions/fullscreen/artwork.svg
[fa]: ../artwork/actions/disk-first-aid/artwork.svg
