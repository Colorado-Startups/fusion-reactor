#!/usr/bin/env python3
"""Headless Blender scene generator for Fusion Reactor designs.

Builds procedural anodized-navy (#001970, sRGB converted to linear RGB) reactor
bays with Plasma Prairie Alpenglow (#FF9B5A, #D26600), Plasma Gold (#F2B233), and
Laser Violet (#7B5CFF) core elements for all three designs:
  - open_lab_micro
  - modular_block_50mw
  - utility_plant_400mw

Run stdlib validation (CI default):
  python3 05_3d_vision/blender/generate_reactor_scenes.py --dry-run

Run in headless Blender (cloud runner or local Blender 4.x):
  blender --background --python 05_3d_vision/blender/generate_reactor_scenes.py -- --out build/glb
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SPAN_FRACTION = 0.68

PALETTE = {
    "navy_anodized": "#001970",
    "snowfield_ground": "#F6F7FB",
    "alpenglow_glow": "#FF9B5A",
    "alpenglow_mark": "#D26600",
    "plasma_gold": "#F2B233",
    "laser_violet": "#7B5CFF",
}

# (scale_xyz_meters, chamber_count, chamber_radius_meters)
SCENE_SPECS: dict[str, tuple[tuple[float, float, float], int, float]] = {
    "open_lab_micro": ((2.4, 1.5, 1.2), 1, 0.35),
    "modular_block_50mw": ((18.0, 14.0, 12.0), 1, 3.2),
    "utility_plant_400mw": ((64.0, 42.0, 22.0), 4, 4.0),
}


def srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str, alpha: float = 1.0) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    return (
        srgb_to_linear(int(h[0:2], 16) / 255.0),
        srgb_to_linear(int(h[2:4], 16) / 255.0),
        srgb_to_linear(int(h[4:6], 16) / 255.0),
        alpha,
    )


def validate_scenes() -> list[str]:
    errs: list[str] = []
    for name, (scale, chambers, radius) in SCENE_SPECS.items():
        if chambers < 1:
            errs.append(f"{name}: chambers must be >= 1")
            continue
        if 2.0 * radius >= min(scale[0], scale[1], scale[2]):
            errs.append(f"{name}: chamber diameter {2.0 * radius} m >= smallest bay dimension {min(scale)} m")
        if chambers > 1:
            span = scale[0] * SPAN_FRACTION
            pitch = span / (chambers - 1)
            if pitch <= 2.0 * radius:
                errs.append(
                    f"{name}: chamber pitch {pitch:.2f} m <= diameter {2.0 * radius:.2f} m inside "
                    f"{SPAN_FRACTION:.2f} span ({span:.2f} m)"
                )
    return errs


def build_blender_scenes(out_dir: Path) -> list[str]:
    import bpy  # lazy import so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    def clear_scene() -> None:
        for obj in list(bpy.data.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        for mesh in list(bpy.data.meshes):
            bpy.data.meshes.remove(mesh, do_unlink=True)
        for mat in list(bpy.data.materials):
            bpy.data.materials.remove(mat, do_unlink=True)

    def make_mat(
        name: str,
        hex_c: str,
        metallic: float = 0.0,
        rough: float = 0.25,
        emission: float = 0.0,
        alpha: float = 1.0,
    ):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        rgba = hex_to_linear_rgba(hex_c, alpha=alpha)
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = rough
        if "Alpha" in bsdf.inputs:
            bsdf.inputs["Alpha"].default_value = alpha
        if emission > 0.0 and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = rgba
            bsdf.inputs["Emission Strength"].default_value = emission
        return mat

    for scene_name, (scale, chambers, radius) in SCENE_SPECS.items():
        clear_scene()
        navy = make_mat("NavyAnodized", PALETTE["navy_anodized"], metallic=0.80, rough=0.34)
        glow = make_mat("AlpenglowPlasma", PALETTE["alpenglow_glow"], emission=4.0)
        mark = make_mat("FLiBeBlanket", PALETTE["alpenglow_mark"], metallic=0.25, rough=0.28, alpha=0.35)
        violet = make_mat("DriverBus", PALETTE["laser_violet"], emission=2.2)

        pad_h = max(0.08, scale[2] * 0.04)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, pad_h / 2.0))
        pad = bpy.context.active_object
        pad.scale = (scale[0], scale[1], pad_h)
        pad.data.materials.append(navy)

        for idx in range(chambers):
            if chambers == 1:
                x = 0.0
            else:
                span = scale[0] * SPAN_FRACTION
                x = -span / 2.0 + idx * (span / (chambers - 1))
            z = pad_h + radius + scale[2] * 0.08
            bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=(x, 0.0, z))
            chamber = bpy.context.active_object
            chamber.data.materials.append(mark)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=radius * 0.45, location=(x, 0.0, z))
            core = bpy.context.active_object
            core.data.materials.append(glow)
            bpy.ops.mesh.primitive_torus_add(
                major_radius=radius * 1.18,
                minor_radius=max(0.04, radius * 0.07),
                location=(x, 0.0, z),
            )
            ring = bpy.context.active_object
            ring.data.materials.append(violet)

        glb_path = out_dir / f"{scene_name}.glb"
        bpy.ops.export_scene.gltf(filepath=str(glb_path), export_format="GLB", export_apply=True)
        exported.append(str(glb_path))

    return exported


def main() -> int:
    raw_argv = sys.argv
    if "--" in raw_argv:
        raw_argv = raw_argv[raw_argv.index("--") + 1 :]
    else:
        raw_argv = raw_argv[1:]

    parser = argparse.ArgumentParser(description="Validate or export headless Blender Fusion Reactor scenes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate palette and spacing without Blender.")
    parser.add_argument("--out", type=Path, default=Path("build/glb"), help="Output directory for GLB exports.")
    args = parser.parse_args(raw_argv)

    errs = validate_scenes()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "ok",
                    "mode": "dry-run",
                    "span_fraction": SPAN_FRACTION,
                    "palette": PALETTE,
                    "linear_navy": hex_to_linear_rgba(PALETTE["navy_anodized"]),
                    "scenes": {k: {"scale_m": v[0], "chambers": v[1], "radius_m": v[2]} for k, v in SCENE_SPECS.items()},
                },
                indent=2,
            )
        )
        return 0

    exported = build_blender_scenes(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": exported}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
