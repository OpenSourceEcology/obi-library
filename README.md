# OBI Library

Building modules of the [Open Building Institute](https://www.openbuildinginstitute.org/library-modules/)
(OBI) as validated part-library entries: wall, stem wall, roof, deck and loft
modules, furniture, and the panels of OBI's aquaponic greenhouses. Each entry
builds its module in FreeCAD from the pieces in OBI's Sweet Home 3D model of
that module. The designs are OBI's, under CC-BY-SA; see [LICENSE.md](LICENSE.md).

This is a sibling library of
[vcs-library](https://github.com/OpenSourceEcology/vcs-library): same entry
structure, same [Schema Canon](https://wiki.opensourceecology.org/wiki/Schema_Canon)
slots, and the same validator toolkit, `libtools`, which it uses from
vcs-library rather than carrying a copy. See [GOVERNANCE.md](GOVERNANCE.md).

## Contents

Every entry is in `library/modules/` and carries an `interface` block with
`system: obi`, so layout editors such as
[Iconic CAD](https://github.com/OpenSourceEcology/iconic-cad) can place them.
OBI names modules width x height x thickness, in feet, feet and inches
(`Wall_Insulated_(3x8x6.5)` is 36 in wide, 96 in tall, 6.5 in thick). Stem
walls are named rise x length x thickness (`StemWall_Insulated_(2x4x6.5)` is
24 in tall and 48 in long), and roofs and decks width x length x thickness.
Where an entry departs from OBI's model or instruction deck, `meta.yaml` lists
the difference under `known_issues`.

### 2016 aquaponic greenhouse panels

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `chicken_door_wall_48` | Plywood wall module with chicken door, 48 in | 48 x 6.5 x 96 | wall | 16 | `Wall_ChickenDoor.sh3d` |
| `glazed_door_frame_48` | Door frame wall module with glazed door, 48 in | 48 x 6.5 x 96 | wall | 31 | `Door_Frame_(4x8x6).sh3d` |
| `glazed_roof_vent_4x16` | Glazed roof module with vent, 4 x 16 ft | 48.25 x 192 x 9 | roof | 28 | `Roof_Glazed_Vent_(4x16x8).sh3d` |
| `glazed_vent_wall_48` | Glazed wall module with vent, 48 in | 48 x 7.5 x 96 | wall | 23 | `Wall_Glazed_Vent_(4x8x6).sh3d` |
| `glazed_wall_39` | Glazed wall module, 39 in | 39 x 6.5 x 96 | wall | 10 | `Wall_Glazed_(3x8x6).sh3d` |
| `glazed_wall_48` | Glazed wall module, 48 in | 48 x 6.5 x 96 | wall | 10 | `Wall_Glazed_(4x8x6).sh3d` |
| `plywood_wall_48` | Plywood wall module, 48 in | 48 x 6 x 96 | wall | 6 | `Wall_Glazed_(4x8x6).sh3d` |

### Greenhouse modules of the module library

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `glazed_door_4x8x6_5` | Glazed door module, 4 x 8 ft, 6.5 in | 48 x 6.5 x 96 | wall | 31 | `Door_Glazed_Assembly_(4x8x6.5).sh3d` |
| `glazed_roof_vent_4x16x9` | Glazed roof module with vent, 4 x 16 ft, 9 in | 48 x 192 x 9 | roof | 34 | `Roof_Glazed_Vent_(4x16x9).sh3d` |
| `glazed_vent_wall_4x8x7_5` | Glazed wall module with vent, 4 x 8 ft, 7.5 in | 48 x 7.25 x 96 | wall | 21 | `Wall_Glazed_Vent_(4x8x7.5).sh3d` |
| `window_wall_4x8x6_5` | Window wall module, 4 x 8 ft, 6.5 in | 48 x 6.5 x 96 | wall | 23 | `Window_(4x8x6.5).sh3d` |

### Insulated walls

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `insulated_wall_1x8x4_5` | Insulated wall module, 1 x 8 ft, 4.5 in | 12 x 4.5 x 96 | wall | 6 | `Wall_Insulated_(1x8x4.5).sh3d` |
| `insulated_wall_1x8x6_5` | Insulated wall module, 1 x 8 ft, 6.5 in | 12 x 6.5 x 96 | wall | 6 | `Wall_Insulated_(1x8x6.5).sh3d` |
| `insulated_wall_2x8x4_5` | Insulated wall module, 2 x 8 ft, 4.5 in | 24 x 4.5 x 96 | wall | 6 | `Wall_Insulated_(2x8x4.5).sh3d` |
| `insulated_wall_2x8x6_5` | Insulated wall module, 2 x 8 ft, 6.5 in | 24 x 6.5 x 96 | wall | 6 | `Wall_Insulated_(2x8x6.5).sh3d` |
| `insulated_wall_3x8x4_5` | Insulated wall module, 3 x 8 ft, 4.5 in | 36 x 4.5 x 96 | wall | 7 | `Wall_Insulated_(3x8x4.5).sh3d` |
| `insulated_wall_3x8x6_5` | Insulated wall module, 3 x 8 ft, 6.5 in | 36 x 6.5 x 96 | wall | 7 | `Wall_Insulated_(3x8x6.5).sh3d` |
| `insulated_wall_4x8x4_5` | Insulated wall module, 4 x 8 ft, 4.5 in | 48 x 4.5 x 96 | wall | 8 | `Wall_Insulated_(4x8x4.5).sh3d` |
| `insulated_wall_4x8x6_5` | Insulated wall module, 4 x 8 ft, 6.5 in | 48 x 6.5 x 96 | wall | 8 | `Wall_Insulated_(4x8x6.5).sh3d` |

### Stem walls

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `insulated_stem_wall_1x16x6_5` | Insulated stem wall module, 1 ft rise x 16 ft, 6.5 in | 192 x 6.5 x 12 | wall | 19 | `StemWall_Insulated_(1x16x6.5).sh3d` |
| `insulated_stem_wall_1x3x6_5` | Insulated stem wall module, 1 ft rise x 3 ft, 6.5 in | 36 x 6.5 x 12 | wall | 7 | `StemWall_Insulated_(1x3x6.5).sh3d` |
| `insulated_stem_wall_1x4x6_5` | Insulated stem wall module, 1 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 12 | wall | 8 | `StemWall_Insulated_(1x4x6.5).sh3d` |
| `insulated_stem_wall_2x3x6_5` | Insulated stem wall module, 2 ft rise x 3 ft, 6.5 in | 36 x 6.5 x 24 | wall | 7 | `StemWall_Insulated_(2x3x6.5).sh3d` |
| `insulated_stem_wall_2x4x6_5` | Insulated stem wall module, 2 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 24 | wall | 8 | `StemWall_Insulated_(2x4x6.5).sh3d` |
| `insulated_stem_wall_3x4x6_5` | Insulated stem wall module, 3 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 36 | wall | 8 | `StemWall_Insulated_(3x4x6.5).sh3d` |
| `insulated_stem_wall_4x4x6_5` | Insulated stem wall module, 4 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 48 | wall | 8 | `StemWall_Insulated_(4x4x6.5).sh3d` |
| `glazed_stem_wall_1x4x6_5` | Glazed stem wall module, 1 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 12 | wall | 11 | `StemWall_Glazed_(1x4x6.5).sh3d` |
| `glazed_stem_wall_2x4x6_5` | Glazed stem wall module, 2 ft rise x 4 ft, 6.5 in | 48 x 6.5 x 24 | wall | 11 | `StemWall_Glazed_(2x4x6.5).sh3d` |

### Insulated roofs

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `insulated_roof_3x12x12` | Insulated roof module, 3 x 12 ft, 12 in | 36 x 144 x 12 | roof | 26 | `Roof_Insulated_Flat_(3x12x12).sh3d` |
| `insulated_roof_3x16x6_5` | Insulated roof module, 3 x 16 ft, 6.5 in | 36 x 192 x 6.5 | roof | 17 | `Roof_Insulated_Flat_(3x16x6.5).sh3d` |
| `insulated_roof_3x8x6_5` | Insulated roof module, 3 x 8 ft, 6.5 in | 36 x 96 x 6.5 | roof | 11 | `Roof_Insulated_Flat_(3x8x6.5).sh3d` |
| `insulated_roof_4x12x12` | Insulated roof module, 4 x 12 ft, 12 in | 48 x 144 x 12 | roof | 26 | `Roof_Insulated_Flat_(4x12x12).sh3d` |
| `insulated_roof_4x12x6_5` | Insulated roof module, 4 x 12 ft, 6.5 in | 48 x 144 x 6.5 | roof | 15 | `Roof_Insulated_Flat_(4x12x6.5).sh3d` |
| `insulated_roof_4x16x12` | Insulated roof module, 4 x 16 ft, 12 in | 48 x 192 x 12 | roof | 30 | `Roof_Insulated_Flat_(4x16x12).sh3d` |
| `insulated_roof_4x16x6_5` | Insulated roof module, 4 x 16 ft, 6.5 in | 48 x 192 x 6.5 | roof | 17 | `Roof_Insulated_Flat_(4x16x6.5).sh3d` |
| `insulated_roof_4x8x6_5` | Insulated roof module, 4 x 8 ft, 6.5 in | 48 x 96 x 6.5 | roof | 11 | `Roof_Insulated_Flat_(4x8x6.5).sh3d` |

### Decks and lofts

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `multipurpose_deck_4x7_boards` | Multipurpose deck module, 4 x 7 ft, 2x4 decking | 48 x 84 x 5 | floor | 23 | `Deck_(4x7).sh3d` |
| `multipurpose_deck_4x7_plywood` | Multipurpose deck module, 4 x 7 ft, plywood top | 48 x 84 x 4 | floor | 11 | `Deck_(4x7).sh3d` |
| `multipurpose_deck_4x8_boards` | Multipurpose deck module, 4 x 8 ft, 2x4 decking | 48 x 96 x 5 | floor | 24 | `Deck_(4x8).sh3d` |
| `multipurpose_deck_4x8_plywood` | Multipurpose deck module, 4 x 8 ft, plywood top | 48 x 96 x 4 | floor | 12 | `Deck_(4x8).sh3d` |
| `loft_canopy_7x8` | Loft canopy, 7 x 8 ft | 83.25 x 72 x 60 | assembly | 7 | `Loft_7x8.sh3d` |
| `loft_canopy_8x8` | Loft canopy, 8 x 8 ft | 95.25 x 71.9995 x 60 | assembly | 7 | `Loft_8x8.sh3d` |
| `loft_wall` | Loft wall | 4.5 x 92.25 x 76 | assembly | 4 | `Loft_7x8.sh3d` |
| `multipurpose_loft_7x8` | Multipurpose loft, 7 x 8 ft | 84 x 96 x 87.25 | assembly | 38 | `Loft_7x8.sh3d` |
| `multipurpose_loft_8x8` | Multipurpose loft, 8 x 8 ft | 96 x 96 x 87.25 | assembly | 40 | `Loft_8x8.sh3d` |

### Furniture

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `coat_hanger_shelf` | Coat hanger with shelf | 60 x 7.5 x 9.75 | assembly | 12 | `CoatHanger w_ Shelf.sh3d` |
| `loft_steps_storage` | Loft steps with storage | 96 x 18.5 x 72 | assembly | 50 | `LoftSteps_w_Storage.sh3d` |
| `seat_storage` | Seat with storage | 72 x 22 x 18.5 | assembly | 27 | `Seat_w_Storage.sh3d` |
| `wood_table_30x50` | Wood table, 30 x 50 in | 50 x 30 x 29 | assembly | 12 | `WoodTable_(30x50x29).sh3d` |

### 2015 Modular Greenhouse System

| ID | Title | Size (W x D x H, in) | Role | Solids | Source model |
| --- | --- | --- | --- | --- | --- |
| `glazed_edge_wall_a_48` | Glazed edge wall module A, 48 in (2015) | 48 x 6.25 x 96 | wall | 11 | `GH_Wall_Glazed_Edge_A.sh3d` |
| `glazed_edge_wall_b_48` | Glazed edge wall module B, 48 in (2015) | 48 x 6.25 x 96 | wall | 11 | `GH_Wall_Glazed_Edge_B.sh3d` |

## Reference layouts

OBI's whole-building models are kept under `upstream/` as references for
placing the modules. They are not entries.

| Layout | File |
| --- | --- |
| Greenhouse, 12 x 16 ft (180 sf) | `upstream/obi-2026-12-20/structures/Greenhouse 12x16/Greenhouse_12x16.sh3d` |
| Seed Home, 16 x 20 ft (300 sf) | `upstream/obi-2026-12-20/structures/Seed Home 16x20/Seed-Home_16x20_v2.sh3d` |
| Studio, 16 x 16 ft | `upstream/obi-2026-12-20/structures/Studio 16x16/Studio_16x16.sh3d` |
| Modular Greenhouse System, 16 x 16 ft (2015) | `upstream/obi-2026-12-20/modular-greenhouse-2015/Structures/GH_16x16.sh3d` |
| The same, with an interior wall | `upstream/obi-2026-12-20/modular-greenhouse-2015/Structures/GH_16x16_w_InteriorWall.sh3d` |
| Attached greenhouse base plan (2015) | `upstream/obi-2026-12-20/modular-greenhouse-2015/FeF Install/GH_BasePlan.sh3d` |
| Chicken house (2015) | `upstream/obi-2026-12-20/modular-greenhouse-2015/Functional Modules/MGS Chicken House/MGS_ChickenHouse.sh3d` |

OBI's parts catalogues (`catalogs/Lumber _ Boards`, `catalogs/Panels`) and the
rest of the 2015 Modular Greenhouse System folder are kept there too. The 2015
panels that have a 2016 counterpart in this library are not entries; the two
edge panels, which have none, are.

## Layout

```text
library/modules/<id>/    schema.py, compiler.py, meta.yaml, expect.yaml
obi_panels/              shared builder the compilers import
upstream/obi-2026-12-20/ OBI's models and instruction decks, with SOURCES.md
```

## How an entry is built

`schema.py` lists every piece as OBI's Sweet Home 3D model places it: its
centre, elevation, size and rotation in the model, the stock OBI names it by
(`2x6`, `1x2`, `1/2" plywood`, `glazing`, ...), and the index of the model
piece it came from (`sh3d_piece`). `compiler.py` calls `obi_panels.build`,
which adds one solid per piece, named by its role (`Bottom_Plate`, `Stud_1`,
`Sheathing_Exterior`, `Glazing`, `Batten_Left`, `Rafter_2`, ...). Numbers run
left to right as seen from the exterior, then bottom to top. Each piece is a
box, except the 45 degree shelf brackets of the coat hanger, which are wedges.

The schema's `layout` sets how the model is placed in the library frame:

- `wall` and `stem_wall`: modules that stand up, as vcs-library's
  `extwall_*` modules do. X is width, Y is depth with the exterior face toward
  negative Y, Z is height, and the origin is the bottom-left corner of the
  framing seen from outside. Glazing, battens and exterior sheathing are at
  negative Y.
- `flat`: roofs and decks lie flat, as vcs-library's `ceiling_attic_storage`
  does. X is width, Y is length, Z is thickness with the top face up. The slope
  a roof is installed at is not part of the module.
- `upright`: lofts and furniture, Z up, origin at the minimum corner, with the
  side OBI's model draws at y = 0 toward negative Y.

Sweet Home 3D's plan frame is left-handed. `obi_panels` reflects it once, so
every entry is a rotation of the model as Sweet Home 3D shows it, never a
mirror image.

## Roles

`interface.role` takes the roles `libtools` accepts:

| Role | Entries |
| --- | --- |
| `wall` | walls, door and window walls, stem walls |
| `roof` | insulated and glazed roof modules |
| `floor` | multipurpose decks |
| `assembly` | lofts, loft canopies, the loft wall, furniture |

`interface.exterior_face` only takes a horizontal axis. For roofs, decks and
`upright` entries it is set to `-y`, as in vcs-library's flat ceiling entry,
and the entry's `known_issues` says which face it names.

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
overlap except where `expect.yaml` allows it, and that the module fits its
envelope. Generated `out/` and `reports/` files are not committed.
