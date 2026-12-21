"""Multipurpose deck module, 48 in wide, 96 in long, 4 in thick, with
a 1/2 in plywood top.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Deck_(4x8).sh3d`, in inches, in the model's flat frame (x along the
deck's length, y across its width, z up). `obi_panels.panel_box` keeps it
flat: X width, Y length, Z up, origin at the minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_Deck_4x8_Plywood",
    "document_name": "OBI_Deck_4x8_Plywood",
    "units": "in",
    "layout": "flat",
    "frame_z_min_in": 0.0,
    "panel_width_in": 48.0,
    "panel_length_in": 96.0,
    "boards": [
        {"name": "Rim_Side_1", "stock": "2x4", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Rim_Side_2", "stock": "2x4", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Rim_End_1", "stock": "2x4", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Rim_End_2", "stock": "2x4", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_1", "stock": "2x4", "sh3d_piece": 4, "center_x_in": 12.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_4", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_6", "stock": "2x4", "sh3d_piece": 6, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_2", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_3", "stock": "2x4", "sh3d_piece": 8, "center_x_in": 36.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_5", "stock": "2x4", "sh3d_piece": 9, "center_x_in": 60.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Joist_7", "stock": "2x4", "sh3d_piece": 10, "center_x_in": 84.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Plywood_Top", "stock": "1/2\" plywood", "sh3d_piece": 11, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
