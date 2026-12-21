"""Insulated roof module, 36 in wide, 96 in long, 6.5 in thick.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Roof_Insulated_Flat_(3x8x6.5).sh3d`, in inches, in the model's flat frame (x
along the panel's length, y across its width, z through its thickness):
one 2x6 frame with 1/2 in plywood below and on top. `obi_panels.panel_box` keeps
it lying flat, as vcs-library's `ceiling_attic_storage` does: X width, Y
length, Z thickness, origin at the minimum corner. The slope the panel is
installed at is not part of the module.
"""

SCHEMA = {
    "schema_name": "OBI_Insulated_Roof_3x8x6_5",
    "document_name": "OBI_Insulated_Roof_3x8x6_5",
    "units": "in",
    "layout": "flat",
    "frame_z_min_in": 0.0,
    "panel_width_in": 36.0,
    "panel_length_in": 96.0,
    "boards": [
        {"name": "Sheathing_Bottom_1", "stock": "1/2\" plywood", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 18.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 36.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Rafter_1", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rafter_2", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 48.0, "center_y_in": 35.25, "elevation_in": 0.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_1", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 0.75, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 33.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rim_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 95.25, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 33.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Nailer_1", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 4.25, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 5.5, "size_y_in": 33.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Nailer_2", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 91.75, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 5.5, "size_y_in": 33.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_1", "stock": "2x2", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 33.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_2", "stock": "2x2", "sh3d_piece": 8, "center_x_in": 48.0, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 33.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_3", "stock": "2x2", "sh3d_piece": 9, "center_x_in": 72.0, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 33.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Sheathing_Top_1", "stock": "1/2\" plywood", "sh3d_piece": 10, "center_x_in": 48.0, "center_y_in": 18.0, "elevation_in": 6.0, "size_x_in": 96.0, "size_y_in": 36.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
