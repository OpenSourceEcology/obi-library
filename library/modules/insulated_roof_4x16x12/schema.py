"""Insulated roof module, 48 in wide, 192 in long, 12 in thick.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Roof_Insulated_Flat_(4x16x12).sh3d`, in inches, in the model's flat frame (x
along the panel's length, y across its width, z through its thickness):
two 2x6 frames stacked with 1/2 in plywood below and on top. `obi_panels.panel_box` keeps
it lying flat, as vcs-library's `ceiling_attic_storage` does: X width, Y
length, Z thickness, origin at the minimum corner. The slope the panel is
installed at is not part of the module.
"""

SCHEMA = {
    "schema_name": "OBI_Insulated_Roof_4x16x12",
    "document_name": "OBI_Insulated_Roof_4x16x12",
    "units": "in",
    "layout": "flat",
    "frame_z_min_in": 0.0,
    "panel_width_in": 48.0,
    "panel_length_in": 192.0,
    "boards": [
        {"name": "Sheathing_Bottom_1", "stock": "1/2\" plywood", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Bottom_2", "stock": "1/2\" plywood", "sh3d_piece": 1, "center_x_in": 144.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Rafter_1", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 96.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rafter_3", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 96.0, "center_y_in": 47.25, "elevation_in": 0.5, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_1", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_2", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 191.25, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Nailer_1", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 4.25, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 5.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Nailer_2", "stock": "2x6", "sh3d_piece": 7, "center_x_in": 187.75, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 5.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_1", "stock": "2x2", "sh3d_piece": 8, "center_x_in": 24.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_2", "stock": "2x2", "sh3d_piece": 9, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_3", "stock": "2x2", "sh3d_piece": 10, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_4", "stock": "2x2", "sh3d_piece": 11, "center_x_in": 96.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_5", "stock": "2x2", "sh3d_piece": 12, "center_x_in": 120.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_6", "stock": "2x2", "sh3d_piece": 13, "center_x_in": 144.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_7", "stock": "2x2", "sh3d_piece": 14, "center_x_in": 168.0, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Rafter_2", "stock": "2x6", "sh3d_piece": 15, "center_x_in": 96.0, "center_y_in": 0.75, "elevation_in": 6.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rafter_4", "stock": "2x6", "sh3d_piece": 16, "center_x_in": 96.0, "center_y_in": 47.25, "elevation_in": 6.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_3", "stock": "2x6", "sh3d_piece": 17, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_4", "stock": "2x6", "sh3d_piece": 18, "center_x_in": 191.25, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Nailer_3", "stock": "2x6", "sh3d_piece": 19, "center_x_in": 4.25, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 5.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Nailer_4", "stock": "2x6", "sh3d_piece": 20, "center_x_in": 187.75, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 5.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_8", "stock": "2x2", "sh3d_piece": 21, "center_x_in": 24.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_9", "stock": "2x2", "sh3d_piece": 22, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_10", "stock": "2x2", "sh3d_piece": 23, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_11", "stock": "2x2", "sh3d_piece": 24, "center_x_in": 96.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_12", "stock": "2x2", "sh3d_piece": 25, "center_x_in": 120.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_13", "stock": "2x2", "sh3d_piece": 26, "center_x_in": 144.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_14", "stock": "2x2", "sh3d_piece": 27, "center_x_in": 168.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Sheathing_Top_1", "stock": "1/2\" plywood", "sh3d_piece": 28, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 11.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Top_2", "stock": "1/2\" plywood", "sh3d_piece": 29, "center_x_in": 144.0, "center_y_in": 24.0, "elevation_in": 11.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
