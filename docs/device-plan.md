<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Device coverage after v3.0.5

The 43 original IDs keep their paths. Sixteen additions bring the family
to 59 devices. Two alternate states bring the drawing count to 61.
The [Colloid audit](https://github.com/vinceliuice/Colloid-icon-theme/tree/ceac6608ecd0e40025cbc2ebbd32bf0e0f4ebc6a)
supplied names only. Use the [drawing guide](devices.md) for visual decisions.

## Added devices

| Consumer | IDs under `device/` | Selection rule |
| --- | --- | --- |
| Hardware inventory | `gpu`, `fan`, `pci-card`, `network-card` | Prefer the known card type over a generic expansion board. |
| Connector diagram | `ethernet-port`, `telephone-port` | Select the socket by the actual connector. |
| USB peripherals | `usb-receiver`, `docking-station` | A radio receiver and a dock serve different purposes from a storage drive or hub. |
| Input chooser | `touchscreen`, `remote-control` | A touch display is distinct from a pen tablet. |
| Sound and media | `subwoofer`, `radio`, `media-player` | Use the physical device for connected hardware. Keep speaker positions in the channel layout. |
| Card and sensor list | `sim-card`, `smart-card`, `fingerprint-reader` | Authentication prompts and SIM error states remain separate. |

## Compatibility

The [Linux table](../compatibility/linux-names.json) adds 62 keys and
changes one existing target. `multimedia-player` now selects the device.
Callers launching the music application can still use
`application/music-player`. No Tilanux keys were added.

| Request | ID | State |
| --- | --- | --- |
| `printer`, `printer-laser` | `device/printer` | `default` |
| `printer-network`, `printer-remote` | `device/printer` | `network` |
| `drive-partition` | `device/partition` | `default` |
| `drive-multipartition` | `device/partition` | `multiple` |

The network badge covers both wired and wireless printers. Multiple
partitions belong to one volume. Use `device/raid` for an array.

## Outside this pass

Keep symbolic requests separate from these illustrated assets. A
Thunderbolt interface, joined displays, channel positions and authentication
methods need their own context. CompactFlash, Memory Stick, SmartMedia,
Zip media, colorimeters and quadcopters remain deferred until a consumer
needs them. Keep the broader hardware lookup when the form factor is unknown.
