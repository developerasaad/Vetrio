# Copyright (c) 2026 Asaad Khan
# Author: Asaad Khan
# SPDX-License-Identifier: LicenseRef-Vetrio-Community-1.0
"""Typed data contracts for Vetrio design definitions, icons, and exports."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


class VetrioError(Exception):
    """Domain error carrying operation context and canonical identifier."""


@dataclass(frozen=True)
class PaletteRamp:
    light: str
    mid: str
    dark: str
    rim_light: str
    rim_dark: str
    ink: str


@dataclass(frozen=True)
class MaterialRecipe:
    id: str
    recipe_type: str
    gradient_stops: tuple[dict[str, Any], ...]
    rim_stroke: dict[str, Any] | None
    outer_keyline: dict[str, Any] | None
    fill_opacity: float
    supports_appearances: tuple[str, ...]
    contact_shadow: dict[str, Any] | None = None
    inner_boundary: dict[str, Any] | None = None
    inner_luminosity: dict[str, Any] | None = None
    counter_light: dict[str, Any] | None = None


@dataclass(frozen=True)
class FamilyPolicy:
    id: str
    kind: str  # "illustrative" or "symbol"
    view_box: tuple[float, float, float, float]
    nominal_body: tuple[float, float, float, float]
    safe_content: tuple[float, float, float, float]
    default_appearances: tuple[str, ...]
    default_png_sizes: tuple[int, ...]
    supports_native_containers: bool
    supports_recolorable: bool = False
    emblem_anchor: dict[str, float] | None = None
    stroke_width: float | None = None
    line_cap: str | None = None
    line_join: str | None = None


@dataclass(frozen=True)
class DesignSystem:
    root: Path
    version: str
    palettes: dict[str, PaletteRamp]
    colors: dict[str, str]
    appearances: dict[str, dict[str, Any]]
    lighting: dict[str, Any]
    materials: dict[str, MaterialRecipe]
    families: dict[str, FamilyPolicy]
    geometry_files: dict[str, Path]


@dataclass(frozen=True)
class LayerBinding:
    layer_id: str
    material: str | None = None
    palette: str | None = None
    color: str | None = None
    stroke_color: str | None = None
    shadow: str | None = None
    opacity: float | None = None
    clip_to: str | None = None
    preserve_geometry_paint: bool = False


@dataclass(frozen=True)
class StateDef:
    name: str
    description: str = ""
    show_layers: tuple[str, ...] = ()
    hide_layers: tuple[str, ...] = ()
    layer_overrides: dict[str, dict[str, Any]] = field(default_factory=dict)
    element_attrs: dict[str, dict[str, str]] = field(default_factory=dict)


@dataclass(frozen=True)
class IconDescriptor:
    id: str
    family: str
    title: str
    description: str
    descriptor_path: Path
    source_path: Path
    layers: dict[str, LayerBinding]
    appearances: tuple[str, ...]
    states: dict[str, StateDef] = field(default_factory=dict)
    default_state: str | None = None
    optical_sizes: dict[str, Path] = field(default_factory=dict)
    directional: bool = False
    recolorable: bool = False
    provenance: str | dict[str, Any] = "original"
    keywords: tuple[str, ...] = ()
    schema: int = 1
    export_native_containers: bool | None = None
    png_sizes: tuple[int, ...] | None = None
    emblem_demo_parent: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ResolvedSelection:
    icon: IconDescriptor
    family: FamilyPolicy
    appearance: str
    state: str | None
    optical_size: str | None
    rtl: bool
    source_path: Path
    effective_layers: dict[str, LayerBinding]
    hidden_layers: frozenset[str]
    element_attrs: dict[str, dict[str, str]]
    recolorable: bool

    @property
    def selection_key(self) -> str:
        parts = [self.icon.id]
        if self.state and self.state != "default":
            parts.append(f"state={self.state}")
        if self.appearance != "default":
            parts.append(f"appearance={self.appearance}")
        if self.optical_size:
            parts.append(f"optical={self.optical_size}")
        if self.rtl:
            parts.append("dir=rtl")
        return "|".join(parts)

    @property
    def output_stem(self) -> str:
        category, name = self.icon.id.split("/", 1)
        suffixes: list[str] = []
        if self.state and self.state != "default":
            suffixes.append(self.state)
        if self.optical_size:
            suffixes.append(self.optical_size)
        if self.appearance != "default":
            suffixes.append(self.appearance)
        if self.rtl:
            suffixes.append("rtl")
        stem = name if not suffixes else f"{name}--" + "--".join(suffixes)
        return f"{category}/{stem}"


@dataclass(frozen=True)
class ExportArtifact:
    icon_id: str
    selection_key: str
    output_stem: str
    format: str
    rel_path: str
    appearance: str
    state: str | None
    optical_size: str | None
    rtl: bool
    width: int | None
    height: int | None
    sha256: str
    size_bytes: int
    entries: tuple[str, ...] = ()
