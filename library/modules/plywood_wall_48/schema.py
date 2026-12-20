"""Plywood wall module, 48 in wide, 96 in tall.

OBI publishes no Sweet Home 3D model for this panel. Its instruction deck
("Wall Module - Plywood Wall") lists 3 x 2x6 at 93 in, 2 x 2x6 at 48 in and
one 1/2 in treated plywood panel 48 x 96 in. The framing boards below are the
ones in `Wall_Glazed_(4x8x6).sh3d` (same cut list); the plywood sheet takes the
glazing sheet's place on the outer face. Frame as in the other walls: x along
the height, y across the width, z through the thickness; `obi_panels.panel_box`
stands it up with the exterior toward -Y.
"""

SCHEMA = {
    "schema_name": "OBI_Plywood_Wall_48",
    "document_name": "OBI_Plywood_Wall_48",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Bottom_Plate", "stock": "2x6 (h)", "sh3d_piece": 0, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6 (h)", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6 (h)", "sh3d_piece": 2, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6 (h)", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6 (h)", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Plywood_Sheet", "stock": "1/2 in treated plywood", "sh3d_piece": None, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
