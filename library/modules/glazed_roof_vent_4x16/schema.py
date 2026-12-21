"""Glazed roof module with vent, 48 in wide, 192 in long.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Roof_Glazed_Vent_(4x16x8).sh3d`, in inches, in the model's flat frame (x along
the panel's 192 in length, y across its 48 in width, z through its thickness).
`obi_panels.panel_box` keeps it lying flat, as vcs-library's
`ceiling_attic_storage` does: X width, Y length, Z thickness with the glazing
on top, origin at the framing's minimum corner. The slope the panel is
installed at is not part of the module.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Roof_Vent_4x16",
    "document_name": "OBI_Glazed_Roof_Vent_4x16",
    "units": "in",
    "layout": "flat",
    "frame_z_min_in": 0.0,
    "panel_width_in": 48.0,
    "panel_length_in": 192.0,
    "boards": [
        {"name": "Rafter_Left", "stock": "2x8", "sh3d_piece": 0, "center_x_in": 96.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Rafter_Right", "stock": "2x8", "sh3d_piece": 1, "center_x_in": 96.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Cross_End_1", "stock": "2x8", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Cross_End_2", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 191.25, "center_y_in": 24.0, "elevation_in": 1.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Rafter_Middle", "stock": "2x8", "sh3d_piece": 4, "center_x_in": 108.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 165.0, "size_y_in": 1.5, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Cross_Vent", "stock": "2x8", "sh3d_piece": 5, "center_x_in": 24.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Vent_Cleat_1", "stock": "2x2", "sh3d_piece": 6, "center_x_in": 12.75, "center_y_in": 16.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 22.5, "size_z_in": 1.5, "angle_deg": 90},
        {"name": "Vent_Cleat_2", "stock": "2x2", "sh3d_piece": 7, "center_x_in": 12.75, "center_y_in": 32.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 22.5, "size_z_in": 1.5, "angle_deg": 90},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 8, "center_x_in": 108.0, "center_y_in": 24.0, "elevation_in": 7.25, "size_x_in": 168.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Shim_1", "stock": "3/8 Plywood", "sh3d_piece": 9, "center_x_in": 13.25, "center_y_in": 1.25, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Shim_5", "stock": "3/8 Plywood", "sh3d_piece": 10, "center_x_in": 13.25, "center_y_in": 46.75, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Shim_2", "stock": "3/8 Plywood", "sh3d_piece": 11, "center_x_in": 13.25, "center_y_in": 16.0, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Shim_4", "stock": "3/8 Plywood", "sh3d_piece": 12, "center_x_in": 13.25, "center_y_in": 32.0, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Shim_3", "stock": "3/8 Plywood", "sh3d_piece": 13, "center_x_in": 1.25, "center_y_in": 24.0, "elevation_in": 7.25, "size_x_in": 2.5, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Batten_2", "stock": "1x2", "sh3d_piece": 14, "center_x_in": 144.0, "center_y_in": 0.75, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_3", "stock": "1x2", "sh3d_piece": 15, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 7.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_1", "stock": "1x2", "sh3d_piece": 16, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_4", "stock": "1x2", "sh3d_piece": 17, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_5", "stock": "1x2", "sh3d_piece": 18, "center_x_in": 144.0, "center_y_in": 47.25, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Glazing_1", "stock": "vent glazing", "sh3d_piece": 19, "center_x_in": 13.5, "center_y_in": 24.0, "elevation_in": 7.75, "size_x_in": 24.0, "size_y_in": 45.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Vent_Glazing_2", "stock": "vent glazing", "sh3d_piece": 21, "center_x_in": 30.0, "center_y_in": 24.0, "elevation_in": 7.75, "size_x_in": 24.5, "size_y_in": 45.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Vent_Frame_1", "stock": "Plywood", "sh3d_piece": 23, "center_x_in": 19.5, "center_y_in": 1.75, "elevation_in": 8.25, "size_x_in": 39.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_6", "stock": "Plywood", "sh3d_piece": 24, "center_x_in": 19.5, "center_y_in": 46.25, "elevation_in": 8.25, "size_x_in": 39.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_2", "stock": "Plywood", "sh3d_piece": 25, "center_x_in": 1.75, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 3.5, "size_y_in": 41.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_5", "stock": "Plywood", "sh3d_piece": 26, "center_x_in": 37.25, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 3.5, "size_y_in": 41.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_3", "stock": "Plywood", "sh3d_piece": 27, "center_x_in": 25.75, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 3.5, "size_y_in": 41.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_4", "stock": "Plywood", "sh3d_piece": 28, "center_x_in": 31.5, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 8.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Seal_Strip", "stock": "carpet", "sh3d_piece": 29, "center_x_in": 96.0, "center_y_in": 48.125, "elevation_in": 5.25, "size_x_in": 192.0, "size_y_in": 0.25, "size_z_in": 2.0, "angle_deg": 0},
    ],
}
