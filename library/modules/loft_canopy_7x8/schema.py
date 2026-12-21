"""Canopy for the 7 x 8 ft multipurpose loft: 2x2 posts and rails with
1x8 boards along one side and one end of the platform.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Loft_7x8.sh3d` (OBI also exports them alone as `LoftCanopy_7x8`), in
inches, modelled standing. `loft_offset_in` is where this entry's origin sits
in the `multipurpose_loft_7x8` entry's frame. `obi_panels.panel_box` with
`layout: upright` places it as in the loft entry, origin at its own minimum
corner.
"""

SCHEMA = {
    "schema_name": "OBI_Loft_Canopy_7x8",
    "document_name": "OBI_Loft_Canopy_7x8",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 84.0,
    "source_y_min_in": 23.625,
    "source_z_min_in": 81.5,
    "loft_offset_in": [0.0, 23.625, 81.5],
    "boards": [
        {"name": "Post_3", "stock": "2x2", "sh3d_piece": 18, "center_x_in": 1.5, "center_y_in": 94.5, "elevation_in": 81.5, "size_x_in": 1.5, "size_y_in": 1.501, "size_z_in": 58.5, "angle_deg": 0},
        {"name": "Post_2", "stock": "2x2", "sh3d_piece": 19, "center_x_in": 82.5, "center_y_in": 94.5, "elevation_in": 82.5, "size_x_in": 1.5, "size_y_in": 1.501, "size_z_in": 58.5, "angle_deg": 0},
        {"name": "Rail_2", "stock": "2x2", "sh3d_piece": 20, "center_x_in": 42.0, "center_y_in": 94.5, "elevation_in": 140.0, "size_x_in": 82.5, "size_y_in": 1.501, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Board_2", "stock": "1x8", "sh3d_piece": 21, "center_x_in": 42.0, "center_y_in": 95.25, "elevation_in": 134.25, "size_x_in": 82.5, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Rail_1", "stock": "2x2", "sh3d_piece": 22, "center_x_in": 82.5, "center_y_in": 58.875, "elevation_in": 140.0, "size_x_in": 69.748, "size_y_in": 1.5, "size_z_in": 1.5, "angle_deg": 270},
        {"name": "Post_1", "stock": "2x2", "sh3d_piece": 23, "center_x_in": 82.5, "center_y_in": 24.75, "elevation_in": 81.5, "size_x_in": 1.5, "size_y_in": 1.5, "size_z_in": 58.5, "angle_deg": 0},
        {"name": "Board_1", "stock": "1x8", "sh3d_piece": 24, "center_x_in": 83.625, "center_y_in": 59.625, "elevation_in": 134.25, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 270},
    ],
}
