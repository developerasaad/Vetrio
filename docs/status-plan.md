<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Status coverage after v3.0.4

The [system audit](../plan/research/native-verification.md#status-expansion)
led to 112 additional drawings across 19 new and 11 existing IDs.
The table lists additions only. The [Linux map](../compatibility/linux-names.json)
adds 291 lookups, including symbolic names and aliases for existing art.

| ID | Added states |
| --- | --- |
| `status/cellular` | `none`, `secured-none`, `low`, `secured-low`, `medium`, `secured-medium`, `good`, `secured-good`, `full`, `secured-full`, `searching`, `off`, `hardware-blocked`, `offline`, `error`, `no-route`, `available`, `connected` |
| `status/bluetooth` | `paired`, `hardware-blocked` |
| `status/bluetooth-tethering` | `available`, `active`, `inactive`, `secured` |
| `status/sim` | `locked`, `missing` |
| `status/wifi` | `secured-none`, `limited-none`, `secured-low`, `limited-low`, `secured-medium`, `limited-medium` |
| `status/ethernet` | `secured` |
| `status/vpn` | `no-route` |
| `status/power-mode` | `balanced` |
| `status/mouse-battery` | `empty`, `caution`, `low`, `medium`, `good`, `full` |
| `status/keyboard-battery` | `empty`, `caution`, `low`, `medium`, `good`, `full` |
| `status/phone-battery` | `empty`, `caution`, `low`, `medium`, `good`, `full` |
| `status/disk-quota` | `normal`, `low`, `high`, `critical` |
| `status/temperature` | `cold`, `normal`, `warm` |
| `status/num-lock` | Single drawing |
| `status/touchpad` | `on`, `off` |
| `status/virtual-keyboard` | `on`, `off` |
| `status/keyboard-backlight` | `off`, `medium` |
| `status/brightness` | `off` |
| `status/orientation` | `portrait`, `landscape`, `portrait-inverse`, `landscape-inverse` |
| `status/rotation` | `locked`, `allowed`, `locked-portrait`, `locked-landscape` |
| `status/microphone` | `low`, `medium`, `high`, `hardware-blocked` |
| `status/volume` | `danger`, `warning` |
| `status/camera-blocked` | Single drawing |
| `status/screen-privacy` | `on`, `off` |
| `status/location-disabled` | Single drawing |
| `status/firewall` | `normal`, `error`, `panic`, `shields-up` |
| `status/notification-progress` | `inactive`, `active` |
| `status/recording` | `paused` |
| `status/weather` | `hail`, `freezing-rain`, `tornado`, `showers-night`, `snow-night`, `overcast-night`, `storm-night`, `unavailable` |
| `status/battery` | `level-0-plugged-in`, `level-10-plugged-in`, `level-20-plugged-in`, `level-30-plugged-in`, `level-40-plugged-in`, `level-50-plugged-in`, `level-60-plugged-in`, `level-70-plugged-in`, `level-80-plugged-in`, `level-90-plugged-in`, `level-100-plugged-in` |

## Selecting a state

For Wi-Fi, use zero, 1–33, 34–66 and 67–100 as the four bands.
Locked and limited requests at 40 and 60 share the medium band.
At 80 and 100 use the existing authentication or limited drawing.
For cellular, 0, 20, 40/60, 80 and 100 select none, low, medium,
good and full. Secured connections use the same scale.

Keep external power separate from charging. In particular, a plugged-in
20% request must retain 20% fill even where an upstream theme links it
to 10%. See [coverage](coverage.md#menu-bar-status) for battery and
keyboard path compatibility.

## Host decisions

Of 246 normalized candidates, 139 resolve through the map. The remaining
107 names have two distinct requirements.

- 105 cellular combinations encode the network technology as well as
  signal. The host should present the protocol label alongside the bars.
  Resolving them to bars alone would discard information.
- `input-keyboard-virtual-show` and `input-keyboard-virtual-hide` request
  actions. The virtual keyboard status reports whether it is on or off.
  Selecting a status for a command can reverse the intended meaning.
