# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Selection resolution linking canonical icons, states, appearances, and optical variants."""

from __future__ import annotations

from dataclasses import replace
from typing import Any

from .model import DesignSystem, IconDescriptor, LayerBinding, ResolvedSelection, VetrioError


def resolve_selection(
    icon: IconDescriptor,
    design: DesignSystem,
    *,
    appearance: str = "default",
    state: str | None = None,
    optical_size: str | None = None,
    rtl: bool = False,
) -> ResolvedSelection:
    family = design.families[icon.family]

    if appearance not in design.appearances:
        raise VetrioError(f"{icon.id}: unknown appearance {appearance!r}")
    if appearance not in icon.appearances:
        raise VetrioError(f"{icon.id}: appearance {appearance!r} is not supported (valid: {icon.appearances})")

    resolved_state: str | None = None
    hidden_layers: set[str] = set()
    element_attrs: dict[str, dict[str, str]] = {}
    effective_layers = dict(icon.layers)

    if icon.states:
        resolved_state = state or icon.default_state
        if resolved_state not in icon.states:
            raise VetrioError(
                f"{icon.id}: unsupported state {resolved_state!r} (valid: {tuple(icon.states)})"
            )
        state_def = icon.states[resolved_state]
        hidden_layers.update(state_def.hide_layers)
        hidden_layers.difference_update(state_def.show_layers)
        for lid, ov in state_def.layer_overrides.items():
            if lid not in effective_layers:
                raise VetrioError(f"{icon.id} state {resolved_state!r}: unknown layer override {lid!r}")
            base = effective_layers[lid]
            effective_layers[lid] = replace(
                base,
                material=ov.get("material", base.material),
                palette=ov.get("palette", base.palette),
                color=ov.get("color", base.color),
                stroke_color=ov.get("strokeColor", base.stroke_color),
                opacity=float(ov["opacity"]) if "opacity" in ov else base.opacity,
            )
        element_attrs = {k: dict(v) for k, v in state_def.element_attrs.items()}
    elif state is not None:
        raise VetrioError(f"{icon.id}: does not declare states (requested {state!r})")

    if optical_size is not None:
        if optical_size not in icon.optical_sizes:
            raise VetrioError(
                f"{icon.id}: unsupported optical size {optical_size!r} (valid: {tuple(icon.optical_sizes)})"
            )
        source_path = icon.optical_sizes[optical_size]
    else:
        source_path = icon.source_path

    if rtl and not icon.directional:
        raise VetrioError(f"{icon.id}: RTL mirroring requested on non-directional icon")

    # Validate that each layer's material supports the requested appearance.
    for lid, binding in effective_layers.items():
        if lid in hidden_layers:
            continue
        if binding.material is not None:
            mat = design.materials[binding.material]
            if appearance not in mat.supports_appearances:
                raise VetrioError(
                    f"{icon.id} layer {lid!r}: material {binding.material!r} does not support appearance {appearance!r}"
                )

    return ResolvedSelection(
        icon=icon,
        family=family,
        appearance=appearance,
        state=resolved_state,
        optical_size=optical_size,
        rtl=rtl,
        source_path=source_path,
        effective_layers=effective_layers,
        hidden_layers=frozenset(hidden_layers),
        element_attrs=element_attrs,
        recolorable=icon.recolorable and appearance == "default",
    )


def default_selections(icon: IconDescriptor) -> list[dict[str, Any]]:
    """Enumerate primary build selections declared by an icon descriptor."""
    selections: list[dict[str, Any]] = []
    states = list(icon.states.keys()) if icon.states else [None]
    for appearance in icon.appearances:
        for state in states:
            selections.append({"appearance": appearance, "state": state, "optical_size": None, "rtl": False})
    primary_state = icon.default_state if icon.states else None
    if icon.family == "action":
        for appearance in icon.appearances:
            for opt in [None, *sorted(icon.optical_sizes)]:
                if opt:
                    selections.append(dict(appearance=appearance, state=primary_state, optical_size=opt, rtl=False))
                if icon.directional:
                    selections.append(dict(appearance=appearance, state=primary_state, optical_size=opt, rtl=True))
        return selections
    optical_states = states if icon.family == "device" else [primary_state]
    appearances = icon.appearances if icon.family in {"document", "device"} else ["default"]
    for opt in sorted(icon.optical_sizes):
        for state in optical_states:
            for appearance in appearances:
                selections.append(dict(appearance=appearance, state=state, optical_size=opt, rtl=False))
    if icon.directional:
        selections.append({"appearance": "default", "state": primary_state, "optical_size": None, "rtl": True})
    return selections


def resolve_mime(table: dict[str, Any], mime_type: str, generic_icon: str | None = None) -> str:
    """Resolve a file type using the exported MIME table and an optional host hint."""
    name = mime_type.partition(";")[0].strip().lower()
    if name in table["mappings"]:
        return table["mappings"][name]
    if generic_icon in table["genericIconClasses"]:
        return table["genericIconClasses"][generic_icon]
    major, slash, subtype = name.partition("/")
    fallback = table["fallbacks"]
    return fallback.get(major, fallback["*"]) if slash and subtype else fallback["*"]
