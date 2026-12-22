<!--
Copyright (c) 2026 Asaad Khan
Author: Asaad Khan
SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
-->

# Drawing status symbols

Start with the state a person needs to recognize at a glance. For example,
a paired Bluetooth device may be disconnected. Keep the radio recognizable
and change only the detail that communicates the relationship.

Use the [menu bar grid](design.md#menu-bar-symbols). On a 24-unit canvas,
start with a 20-unit drawing area and a 1.85-unit rounded stroke. Match
the apparent weight of the adjacent filled symbols at 15 px. A thin gap
that closes at this size needs more room in the source.

## Reference drawings

Use these exported pairs as the first comparison for new work. Each name
is relative to `status/`. Keep the same geometry across appearances.

| References | What to compare |
| --- | --- |
| `cellular--medium`, `wifi--secured-medium`, `wifi--limited-low` | Keep signal levels readable beside a lock or warning. Leave transparent clearance behind the mark. |
| `bluetooth--paired` | Preserve the radio silhouette and the space between pairing marks. |
| `battery--level-60-plugged-in`, `mouse-battery--low` | Keep the terminal and the end of the fill visible. Use the open side for the plug through 60%. Above that, cut the plug out of the fill. |
| `power-mode--balanced`, `keyboard-backlight--off`, `rotation--locked` | Use a gauge, light rays or a turn around the lock. Omit hardware detail that disappears at panel size. |
| `microphone--medium`, `volume--danger` | Compare gain steps in sequence. Keep the warning clear of the speaker. |
| `screen-privacy--on`, `recording--paused` | Distinguish privacy from sharing and pause from stop by shape. |
| `weather--storm-night` | Keep the crescent separate from the cloud and the lightning legible below it. |

## Review the export

Render Default and Dark on light and dark panel surfaces at 15, 22 and
32 px. For the main battery, center the 21 px image in a 15 px row.
Check that only transparent margins are clipped. Inspect the transitions
between adjacent levels, especially 60% to 70%. Verify that the background
shows through cutouts on both surfaces. Preserve the existing foreground
and semantic color roles. The shell owns the panel, motion and text.

Check [lookup decisions](status-plan.md) before adding a state. Compare
existing exports with the previous build when extending a shared master.
