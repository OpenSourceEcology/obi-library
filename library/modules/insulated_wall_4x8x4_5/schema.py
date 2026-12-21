"""Insulated wall module, 48 in wide, 96 in tall, 4.5 in thick.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Wall_Insulated_(4x8x4.5).sh3d`, in inches, in the model's flat frame (x along
the panel's height, y across its width, z through its thickness). The frame
is 2x4 lumber with 1/2 in plywood on both faces.
`obi_panels.panel_box` stands the panel up: X width, Y depth with the
exterior face toward -Y, Z height, origin at the bottom-left corner of the
framing seen from outside.
"""

SCHEMA = {
    "schema_name": "OBI_Insulated_Wall_4x8x4_5",
    "document_name": "OBI_Insulated_Wall_4x8x4_5",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.5,
    "frame_depth_in": 3.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Sheathing_Interior", "stock": "1/2 plywood - bottom", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior", "stock": "1/2 plywood - top", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 4.0, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x4", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x4", "sh3d_piece": 3, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x4", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x4", "sh3d_piece": 6, "center_x_in": 48.0, "center_y_in": 16.0, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 48.0, "center_y_in": 32.0, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
    ],
}
