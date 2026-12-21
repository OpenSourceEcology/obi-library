"""Glazed wall module, 39 in wide, 96 in tall.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Wall_Glazed_(3x8x6).sh3d`, in inches, in the model's flat frame (x along the panel's height,
y across its width, z through its thickness). `obi_panels.panel_box` stands
the panel up: X width, Y depth with the exterior face toward -Y, Z height,
origin at the bottom-left corner of the framing seen from outside.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Wall_39",
    "document_name": "OBI_Glazed_Wall_39",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 39.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 0, "center_x_in": 0.75, "center_y_in": 19.5, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 39.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 48.0, "center_y_in": 38.25, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 19.5, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 39.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "1x2", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 5.75, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "1x2", "sh3d_piece": 6, "center_x_in": 48.0, "center_y_in": 38.25, "elevation_in": 5.75, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Bottom", "stock": "1x2", "sh3d_piece": 7, "center_x_in": 0.75, "center_y_in": 19.5, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 39.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "1x2", "sh3d_piece": 8, "center_x_in": 95.25, "center_y_in": 19.5, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 39.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 9, "center_x_in": 48.0, "center_y_in": 19.5, "elevation_in": 5.5, "size_x_in": 96.0, "size_y_in": 39.0, "size_z_in": 0.25, "angle_deg": 0},
    ],
}
