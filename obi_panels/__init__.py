"""Shared builder for Open Building Institute module entries.

Each entry's ``schema.py`` lists the pieces of one module exactly as they sit
in OBI's Sweet Home 3D model. Each piece gives its centre (``center_x_in``,
``center_y_in``), its elevation (``elevation_in``, the bottom face), its size
before rotation (``size_x_in``, ``size_y_in``, ``size_z_in``) and its rotation
about the vertical axis (``angle_deg``, a multiple of 90).

Sweet Home 3D's plan y axis points down the screen, so its (x, y, elevation)
frame is left-handed: read as a right-handed frame it is the mirror image of
the model Sweet Home 3D displays. Every mapping below first reflects source y
(``y -> -y``), so each entry is a rotation of the model as Sweet Home 3D shows
it, never a mirror image.

``panel_box`` maps a piece into the library frame, chosen by ``layout``:

- ``wall``: panels drawn lying flat, source x along the panel's height, source
  y across its width, source z through its thickness. The panel stands up:
  X is width, Y is depth with the exterior face toward negative Y, Z is
  height. The framing occupies ``0 <= Y <= frame_depth_in`` and the origin is
  the bottom-left corner of the framing seen from outside, as in
  vcs-library's ``extwall_*`` modules. ``exterior_side`` says which source z
  face is the exterior (``high_z`` or ``low_z``).
- ``stem_wall``: short walls drawn lying flat with source x along the wall
  run, source y across its rise and source z through its thickness. Same
  library frame as ``wall``; ``panel_height_in`` is the rise.
- ``flat``: panels that stay flat (roofs, decks), as in vcs-library's
  ``ceiling_attic_storage``: X is width (source y), Y is length (source x),
  Z is thickness with the source's top face up.
- ``upright``: pieces modelled standing as they are used (furniture,
  lofts): Z is up, the source is turned half a turn about Z so that its
  source y = 0 side (the back, where there is one) faces negative Y, and the
  origin is the minimum corner of the source extents given by
  ``source_x_max_in``, ``source_y_min_in`` and ``source_z_min_in``.

``source_turn_deg: 270`` turns a ``wall`` model drawn with its height along
source y (bottom at ``source_y_max_in``) into the usual source frame first.

A piece with ``"taper": "y_to_z_max"`` (``upright`` only) is a right-angle
wedge: full height at its low-y face, narrowing along +y to an edge at its
top. Every other piece is a box.
"""

IN = 25.4


def source_box(board, offset=(0.0, 0.0, 0.0)):
    """Return ((x0, x1), (y0, y1), (z0, z1)) of a piece in source inches."""
    sx = board["size_x_in"]
    sy = board["size_y_in"]
    sz = board["size_z_in"]
    angle = board.get("angle_deg", 0) % 180
    if angle == 90:
        sx, sy = sy, sx
    elif angle != 0:
        raise ValueError("unsupported piece rotation: %r" % board.get("angle_deg"))
    cx = board["center_x_in"] + offset[0]
    cy = board["center_y_in"] + offset[1]
    z0 = board["elevation_in"] + offset[2]
    return (cx - sx / 2, cx + sx / 2), (cy - sy / 2, cy + sy / 2), (z0, z0 + sz)


def _turned(schema, box):
    """Apply ``source_turn_deg`` (a proper rotation in the source frame)."""
    turn = schema.get("source_turn_deg", 0)
    if not turn:
        return box
    (x0, x1), (y0, y1), z = box
    if turn == 270:
        ymax = schema["source_y_max_in"]
        return (ymax - y1, ymax - y0), (x0, x1), z
    raise ValueError("source_turn_deg must be 0 or 270, got %r" % turn)


def panel_box(schema, board, offset=(0.0, 0.0, 0.0)):
    """Return ((X0, X1), (Y0, Y1), (Z0, Z1)) of a piece in library inches."""
    (x0, x1), (y0, y1), (z0, z1) = _turned(schema, source_box(board, offset))
    layout = schema["layout"]
    zmin = schema.get("frame_z_min_in", 0.0)
    if layout == "wall":
        depth = schema["frame_depth_in"]
        side = schema["exterior_side"]
        width = schema["panel_width_in"]
        if side == "high_z":
            return (y0, y1), (zmin + depth - z1, zmin + depth - z0), (x0, x1)
        if side == "low_z":
            return (width - y1, width - y0), (z0 - zmin, z1 - zmin), (x0, x1)
        raise ValueError("exterior_side must be high_z or low_z, got %r" % side)
    if layout == "stem_wall":
        depth = schema["frame_depth_in"]
        rise = schema["panel_height_in"]
        if schema["exterior_side"] != "high_z":
            raise ValueError("stem_wall supports exterior_side high_z only")
        return (x0, x1), (zmin + depth - z1, zmin + depth - z0), (rise - y1, rise - y0)
    if layout == "flat":
        return (y0, y1), (x0, x1), (z0 - zmin, z1 - zmin)
    if layout == "upright":
        xmax = schema["source_x_max_in"]
        ymin = schema["source_y_min_in"]
        zbase = schema["source_z_min_in"]
        return (xmax - x1, xmax - x0), (y0 - ymin, y1 - ymin), (z0 - zbase, z1 - zbase)
    raise ValueError("layout must be wall, stem_wall, flat or upright, got %r" % layout)


def piece_volume_in3(schema, board, offset=(0.0, 0.0, 0.0)):
    """Volume of one piece in cubic inches (a wedge is half its box)."""
    (x0, x1), (y0, y1), (z0, z1) = panel_box(schema, board, offset)
    vol = (x1 - x0) * (y1 - y0) * (z1 - z0)
    return vol / 2 if board.get("taper") else vol


def build(schema, doc, board_groups=(("boards", None),)):
    """Add one solid per piece to ``doc``.

    ``board_groups`` is a sequence of (schema key, offset key) pairs; the
    offset key names a schema entry holding an (x, y, z) shift in source
    inches applied to every piece of that group, or is None.
    """
    import FreeCAD as App

    for boards_key, offset_key in board_groups:
        offset = tuple(schema[offset_key]) if offset_key else (0.0, 0.0, 0.0)
        for board in schema[boards_key]:
            (bx0, bx1), (by0, by1), (bz0, bz1) = panel_box(schema, board, offset)
            taper = board.get("taper")
            if taper:
                if taper != "y_to_z_max" or schema["layout"] != "upright":
                    raise ValueError("unsupported taper %r for layout %r" % (taper, schema["layout"]))
                obj = doc.addObject("Part::Wedge", board["name"])
                obj.Xmin, obj.Xmax = bx0 * IN, bx1 * IN
                obj.Ymin, obj.Ymax = by0 * IN, by1 * IN
                obj.Zmin, obj.Zmax = bz0 * IN, bz1 * IN
                obj.X2min, obj.X2max = bx0 * IN, bx1 * IN
                obj.Z2min, obj.Z2max = bz1 * IN, bz1 * IN
            else:
                obj = doc.addObject("Part::Box", board["name"])
                obj.Length = (bx1 - bx0) * IN
                obj.Width = (by1 - by0) * IN
                obj.Height = (bz1 - bz0) * IN
                obj.Placement.Base = App.Vector(bx0 * IN, by0 * IN, bz0 * IN)
            obj.Label = board["name"]
    doc.recompute()
    return list(doc.Objects)
