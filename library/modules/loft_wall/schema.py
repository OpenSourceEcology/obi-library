"""Wall under one end of the multipurpose loft platform: two layers of 1/2 in
plywood, 4 in apart, 92.25 in long and 76 in tall, set between the loft's
posts.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Loft_7x8.sh3d` (OBI also exports them alone as `LoftWall`; `Loft_8x8.sh3d`
places the same four sheets). `loft_7x8_offset_in` and `loft_8x8_offset_in`
are where this entry's origin sits in the loft entries' frames.
`obi_panels.panel_box` with `layout: upright` places it as in the loft
entries, origin at its own minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_Loft_Wall",
    "document_name": "OBI_Loft_Wall",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 83.0,
    "source_y_min_in": 2.25,
    "source_z_min_in": 0.0,
    "loft_7x8_offset_in": [1.0, 2.25, 0.0],
    "boards": [
        {"name": "Sheet_1", "stock": "1/2\" plywood", "sh3d_piece": 25, "center_x_in": 82.75, "center_y_in": 25.5, "elevation_in": 0.0, "size_x_in": 0.5, "size_y_in": 46.5, "size_z_in": 76.0, "angle_deg": 0},
        {"name": "Sheet_2", "stock": "1/2\" plywood", "sh3d_piece": 26, "center_x_in": 82.75, "center_y_in": 71.25, "elevation_in": 0.0, "size_x_in": 0.5, "size_y_in": 46.5, "size_z_in": 76.0, "angle_deg": 0},
        {"name": "Sheet_3", "stock": "1/2\" plywood", "sh3d_piece": 27, "center_x_in": 78.75, "center_y_in": 25.5, "elevation_in": 0.0, "size_x_in": 0.5, "size_y_in": 46.5, "size_z_in": 76.0, "angle_deg": 0},
        {"name": "Sheet_4", "stock": "1/2\" plywood", "sh3d_piece": 28, "center_x_in": 78.75, "center_y_in": 71.25, "elevation_in": 0.0, "size_x_in": 0.5, "size_y_in": 46.5, "size_z_in": 76.0, "angle_deg": 0},
    ],
    "loft_8x8_offset_in": [1.0, 2.25, 0.0],
}
