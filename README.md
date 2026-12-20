# OBI Greenhouse Library

Wall and roof panels of the [Open Building Institute](https://www.openbuildinginstitute.org/library-modules/)
(OBI) aquaponic greenhouse, as validated part-library entries. Each entry
builds its panel in FreeCAD from the boards in OBI's Sweet Home 3D model of
that panel. The designs are OBI's, under CC-BY-SA; see [LICENSE.md](LICENSE.md).

This is a sibling library of
[vcs-library](https://github.com/OpenSourceEcology/vcs-library): same entry
structure, same [Schema Canon](https://wiki.opensourceecology.org/wiki/Schema_Canon)
slots, and the same validator toolkit, `libtools`, which it uses from
vcs-library rather than carrying a copy. See [GOVERNANCE.md](GOVERNANCE.md).

## Contents

| ID | Title | Size (W x H x D, in) | Source model |
| --- | --- | --- | --- |
| `glazed_wall_48` | Glazed wall module, 48 in | 48 x 96 x 6.5 | `Wall_Glazed_(4x8x6).sh3d` |
| `glazed_wall_39` | Glazed wall module, 39 in | 39 x 96 x 6.5 | `Wall_Glazed_(3x8x6).sh3d` |
| `plywood_wall_48` | Plywood wall module, 48 in | 48 x 96 x 6.0 | framing of `Wall_Glazed_(4x8x6).sh3d` |
| `glazed_vent_wall_48` | Glazed wall module with vent, 48 in | 48 x 96 x 7.5 | `Wall_Glazed_Vent_(4x8x6).sh3d` |
| `chicken_door_wall_48` | Plywood wall module with chicken door, 48 in | 48 x 96 x 6.5 | `Wall_ChickenDoor.sh3d` |
| `glazed_door_frame_48` | Door frame wall module with glazed door, 48 in | 48 x 96 x 6.5 | `Door_Frame_(4x8x6).sh3d`, `Door_Glazed_(4x8x3.5).sh3d` |
| `glazed_roof_vent_4x16` | Glazed roof module with vent, 4 x 16 ft | 48 x 192 x 9.0 (flat) | `Roof_Glazed_Vent_(4x16x8).sh3d` |

All entries are in `library/modules/` and carry an `interface` block with
`system: obi_greenhouse`, so layout editors such as
[Iconic CAD](https://github.com/OpenSourceEcology/iconic-cad) can place them.
Walls have `role: wall`; the roof panel has `role: roof`.

Where an entry departs from OBI's model or instruction deck, `meta.yaml`
lists the difference under `known_issues`.

## Layout

```text
library/modules/<id>/    schema.py, compiler.py, meta.yaml, expect.yaml
obi_panels/              shared builder the compilers import
upstream/obi-2026-12-20/ OBI's Sweet Home 3D models and instruction decks, with SOURCES.md
```

## How an entry is built

`schema.py` lists every board as OBI's Sweet Home 3D model places it, with the
panel lying flat as it is built: source x along the panel's length (a wall's
height), source y across its width, source z through its thickness. Each board
records its stock (`2x6`, `1x2`, `glazing`, ...) and the index of the model
piece it came from (`sh3d_piece`).

`compiler.py` calls `obi_panels.build`, which adds one `Part::Box` per board,
named by its role (`Bottom_Plate`, `Top_Plate`, `Stud_1`, `Glazing`,
`Batten_Left`, ...), in the library convention:

- Walls stand up as vcs-library's `extwall_*` modules do: X is width, Y is
  depth with the exterior face toward negative Y, Z is height, and the origin
  is the bottom-left corner of the framing. The framing fills 0 to 5.5 in in Y;
  glazing, battens or exterior plywood are at negative Y.
- The roof panel lies flat as vcs-library's `ceiling_attic_storage` does: X is
  width, Y is length, Z is thickness with the glazing on top. The slope it is
  installed at is not part of the module.

Both are rotations of OBI's model, never mirror images.

## Validate and compile

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m libtools validate-code --root . --all
```

Output validation and compiling need `freecadcmd`; if it is not on `PATH`, set
`FREECADCMD`:

```bash
.venv/bin/python -m libtools validate-output --root . --all
.venv/bin/python -m libtools compile --root . glazed_wall_48
```

`validate-output` compiles each entry and checks that every solid is valid and
closed, that the solid counts by role match `expect.yaml`, that no two solids
overlap except where `expect.yaml` allows it, and that the panel fits its
envelope. Generated `out/` and `reports/` files are not committed.
