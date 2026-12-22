<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Drawing devices

Start with the feature a person needs to recognize in a list. The GPU
uses three planes on a processor. A CPU in the same row has a single
silver die. Both keep the same package and pin spacing. A graphics card
with two tiny fans would lose that distinction at 16 px.

## Choosing a reference

Use the [source drawings](../artwork/devices/) in pairs. Cover the label,
look at the compact version and ask what distinguishes the two objects.

| Reference | Preserve | Compare with |
| --- | --- | --- |
| GPU | Stacked planes with visible tips | CPU and PCI card |
| Fan | Open spaces between blades, centered hub | Optical disc |
| Network card | Stepped socket inside the board and bracket | PCI card and Ethernet port |
| Docking station | Broad front face and different port shapes | Four equal sockets on the USB hub |
| USB receiver | Short cap, exposed plug and radio waves | Long USB drive with a lanyard opening |
| Touchscreen | Contact point on glass without a stand | Display, tablet and graphics tablet |
| Remote control | Circular control above grouped buttons | Media player with its wheel below the screen |
| Subwoofer | One large recessed cone | Two drivers in a taller speaker |
| SIM card | Cut corner and segmented contact field | SD card and landscape smart card |
| Fingerprint reader | White ridges in a dark sensor | Fingerprint Settings tile |

## Construction

Use the 256-unit device canvas. The nominal body starts at (20, 24)
and measures 216 × 208. Center the identifying feature within the
184 × 180 safe area at (36, 38). Give the object its own contour. A
rounded square belongs here only when it describes the object itself.

Keep related faces parallel. Use a second plane only where it explains
the shape, as on the dock. Light from above and slightly left. Use a
narrow rim to separate graphite from a dark surface and a darker lower
edge to anchor silver on white. Keep contacts attached to their board.
Reserve color for a useful distinction such as the active partition.
Omit branding, model-specific details and decorative fasteners.

Draw both appearances in the same source. Use the existing
`data-dark-fill`, `data-dark-stroke` and `data-dark-stop-color` attributes
when the automatic conversion would lose contrast or change a signal.
The artwork owns these paints. Bind its groups with `preserveGeometryPaint`.

## Small sizes and states

In `compact.svg`, remove the cast shadow. Widen key openings and simplify
repeated marks. For example, the fan goes from seven blades to five.
Keep the identifying relationship intact. A headset still needs the
boom to reach the earcup. Compare both appearances at 16, 22, 24 and
32 px against regular artwork at 48 and 128 px.

Use a state when the object stays the same. Keep the base state named
`default` to preserve unsuffixed paths. Give both masters the same layer
IDs. Hide the local indicator when the printer shows a network badge.
Use the same enclosure for one or several selected partitions.

Check the [lookup decisions](device-plan.md) before assigning a name.
Render the exports through the pipeline. Inspect the silhouettes on
light and dark backgrounds and verify the compact files for every state.
