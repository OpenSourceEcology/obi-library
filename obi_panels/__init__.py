"""Shared builder for Open Building Institute panel entries.

Each entry's ``schema.py`` lists the boards of one panel exactly as they sit in
OBI's Sweet Home 3D model, where the panel lies flat as it is built:

- source x runs along the panel's length (its height for a wall),
- source y runs across its width,
- source z is its thickness, measured up from the work table.

Each board gives its centre (``center_x_in``, ``center_y_in``), its elevation
(``elevation_in``, the bottom face), its size before rotation (``size_x_in``,
``size_y_in``, ``size_z_in``) and its rotation about z (``angle_deg``, 0 or 90).

``panel_box`` maps a board into the library convention:

- ``layout: wall`` stands the panel up: X is width, Y is depth with the
  exterior face toward negative Y, Z is height. The framing occupies
  0 <= Y <= frame depth and the origin is the bottom-left corner of the
  framing, as in vcs-library's ``extwall_*`` modules.
- ``layout: flat`` keeps the panel lying flat, as in vcs-library's
  ``ceiling_attic_storage``: X is width, Y is length, Z is thickness with the
  outer (glazed) face up, origin at the framing's minimum corner.

Both mappings are rotations of the source model, never mirror images.
"""

IN = 25.4


def source_box(board, offset=(0.0, 0.0, 0.0)):
    """Return ((x0, x1), (y0, y1), (z0, z1)) of a board in source inches."""
    sx = board["size_x_in"]
    sy = board["size_y_in"]
    sz = board["size_z_in"]
    angle = board.get("angle_deg", 0) % 180
    if angle == 90:
        sx, sy = sy, sx
    elif angle != 0:
        raise ValueError("unsupported board rotation: %r" % board.get("angle_deg"))
    cx = board["center_x_in"] + offset[0]
    cy = board["center_y_in"] + offset[1]
    z0 = board["elevation_in"] + offset[2]
    return (cx - sx / 2, cx + sx / 2), (cy - sy / 2, cy + sy / 2), (z0, z0 + sz)


def panel_box(schema, board, offset=(0.0, 0.0, 0.0)):
    """Return ((X0, X1), (Y0, Y1), (Z0, Z1)) of a board in library inches."""
    (x0, x1), (y0, y1), (z0, z1) = source_box(board, offset)
    width = schema["panel_width_in"]
    zmin = schema["frame_z_min_in"]
    layout = schema["layout"]
    if layout == "wall":
        depth = schema["frame_depth_in"]
        side = schema["exterior_side"]
        if side == "high_z":
            return (width - y1, width - y0), (zmin + depth - z1, zmin + depth - z0), (x0, x1)
        if side == "low_z":
            return (y0, y1), (z0 - zmin, z1 - zmin), (x0, x1)
        raise ValueError("exterior_side must be high_z or low_z, got %r" % side)
    if layout == "flat":
        return (width - y1, width - y0), (x0, x1), (z0 - zmin, z1 - zmin)
    raise ValueError("layout must be wall or flat, got %r" % layout)


def build(schema, doc, board_groups=(("boards", None),)):
    """Add one Part::Box per board to ``doc``.

    ``board_groups`` is a sequence of (schema key, offset key) pairs; the
    offset key names a schema entry holding an (x, y, z) shift in source
    inches applied to every board of that group, or is None.
    """
    import FreeCAD as App

    for boards_key, offset_key in board_groups:
        offset = tuple(schema[offset_key]) if offset_key else (0.0, 0.0, 0.0)
        for board in schema[boards_key]:
            (bx0, bx1), (by0, by1), (bz0, bz1) = panel_box(schema, board, offset)
            obj = doc.addObject("Part::Box", board["name"])
            obj.Label = board["name"]
            obj.Length = (bx1 - bx0) * IN
            obj.Width = (by1 - by0) * IN
            obj.Height = (bz1 - bz0) * IN
            obj.Placement.Base = App.Vector(bx0 * IN, by0 * IN, bz0 * IN)
    doc.recompute()
    return list(doc.Objects)
