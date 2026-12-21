"""Multipurpose deck module, 48 in wide, 96 in long, 5 in thick, with
2x4 decking.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Deck_(4x8).sh3d`, in inches, in the model's flat frame (x along the
deck's length, y across its width, z up). `obi_panels.panel_box` keeps it
flat: X width, Y length, Z up, origin at the minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_Deck_4x8_Boards",
    "document_name": "OBI_Deck_4x8_Boards",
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
        {"name": "Decking_1", "stock": "2x4", "sh3d_piece": 25, "center_x_in": 48.0, "center_y_in": 1.75, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_13", "stock": "2x4", "sh3d_piece": 26, "center_x_in": 48.0, "center_y_in": 46.25, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_2", "stock": "2x4", "sh3d_piece": 27, "center_x_in": 48.0, "center_y_in": 5.458, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_3", "stock": "2x4", "sh3d_piece": 28, "center_x_in": 48.0, "center_y_in": 9.167, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_4", "stock": "2x4", "sh3d_piece": 29, "center_x_in": 48.0, "center_y_in": 12.875, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_5", "stock": "2x4", "sh3d_piece": 30, "center_x_in": 48.0, "center_y_in": 16.583, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_6", "stock": "2x4", "sh3d_piece": 31, "center_x_in": 48.0, "center_y_in": 20.292, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_7", "stock": "2x4", "sh3d_piece": 32, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_8", "stock": "2x4", "sh3d_piece": 33, "center_x_in": 48.0, "center_y_in": 27.708, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_9", "stock": "2x4", "sh3d_piece": 34, "center_x_in": 48.0, "center_y_in": 31.417, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_10", "stock": "2x4", "sh3d_piece": 35, "center_x_in": 48.0, "center_y_in": 35.125, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_12", "stock": "2x4", "sh3d_piece": 36, "center_x_in": 48.0, "center_y_in": 42.542, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Decking_11", "stock": "2x4", "sh3d_piece": 37, "center_x_in": 48.0, "center_y_in": 38.833, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 3.5, "size_z_in": 1.5, "angle_deg": 0},
    ],
}
