"""Glazed roof module with vent, 48 in wide, 192 in long, 9 in thick.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Roof_Glazed_Vent_(4x16x9).sh3d`, in inches, in the model's flat frame (x along
the panel's length, y across its width, z through its thickness): a 2x8 frame
with 2x2 cross members, polycarbonate glazing with 1x2 battens, and a vent
sash at one end. `obi_panels.panel_box` keeps it lying flat: X width, Y
length, Z thickness with the glazing on top. The slope the panel is installed
at is not part of the module.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Roof_Vent_4x16x9",
    "document_name": "OBI_Glazed_Roof_Vent_4x16x9",
    "units": "in",
    "layout": "flat",
    "frame_z_min_in": 0.0,
    "panel_width_in": 48.0,
    "panel_length_in": 192.0,
    "boards": [
        {"name": "Rafter_1", "stock": "2x8", "sh3d_piece": 0, "center_x_in": 96.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Rafter_2", "stock": "2x8", "sh3d_piece": 1, "center_x_in": 96.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Rim_1", "stock": "2x8", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Rim_2", "stock": "2x8", "sh3d_piece": 3, "center_x_in": 191.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Nailer_1", "stock": "2x8", "sh3d_piece": 4, "center_x_in": 5.125, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 7.25, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Nailer_2", "stock": "2x8", "sh3d_piece": 5, "center_x_in": 186.875, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 7.25, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_2", "stock": "2x2", "sh3d_piece": 6, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_3", "stock": "2x2", "sh3d_piece": 7, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_4", "stock": "2x2", "sh3d_piece": 8, "center_x_in": 96.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_5", "stock": "2x2", "sh3d_piece": 9, "center_x_in": 120.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_6", "stock": "2x2", "sh3d_piece": 10, "center_x_in": 144.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_7", "stock": "2x2", "sh3d_piece": 11, "center_x_in": 168.0, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_1", "stock": "2x2", "sh3d_piece": 12, "center_x_in": 24.75, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Vent_Cleat_1", "stock": "2x2", "sh3d_piece": 13, "center_x_in": 12.75, "center_y_in": 16.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 22.5, "size_z_in": 1.5, "angle_deg": 90},
        {"name": "Vent_Cleat_2", "stock": "2x2", "sh3d_piece": 14, "center_x_in": 12.75, "center_y_in": 32.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 22.5, "size_z_in": 1.5, "angle_deg": 90},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 15, "center_x_in": 108.0, "center_y_in": 24.0, "elevation_in": 7.25, "size_x_in": 168.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Glazing_Strip_1", "stock": "glazing strip", "sh3d_piece": 16, "center_x_in": 13.25, "center_y_in": 1.25, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Glazing_Strip_5", "stock": "glazing strip", "sh3d_piece": 17, "center_x_in": 13.25, "center_y_in": 46.75, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Glazing_Strip_2", "stock": "glazing strip", "sh3d_piece": 18, "center_x_in": 13.25, "center_y_in": 16.0, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 1.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Glazing_Strip_4", "stock": "glazing strip", "sh3d_piece": 19, "center_x_in": 13.25, "center_y_in": 32.0, "elevation_in": 7.25, "size_x_in": 21.5, "size_y_in": 1.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Glazing_Strip_3", "stock": "glazing strip", "sh3d_piece": 20, "center_x_in": 1.25, "center_y_in": 24.0, "elevation_in": 7.25, "size_x_in": 48.0, "size_y_in": 2.5, "size_z_in": 0.25, "angle_deg": 270},
        {"name": "Vent_Glazing", "stock": "vent glazing", "sh3d_piece": 21, "center_x_in": 13.5, "center_y_in": 24.0, "elevation_in": 7.75, "size_x_in": 24.0, "size_y_in": 45.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Batten_2", "stock": "1x2", "sh3d_piece": 26, "center_x_in": 144.0, "center_y_in": 0.75, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_3", "stock": "1x2", "sh3d_piece": 27, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 7.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_4", "stock": "1x2", "sh3d_piece": 28, "center_x_in": 191.25, "center_y_in": 24.0, "elevation_in": 7.5, "size_x_in": 1.5, "size_y_in": 43.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_1", "stock": "1x2", "sh3d_piece": 29, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_5", "stock": "1x2", "sh3d_piece": 30, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_6", "stock": "1x2", "sh3d_piece": 31, "center_x_in": 144.0, "center_y_in": 47.25, "elevation_in": 7.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_1", "stock": "1x3", "sh3d_piece": 32, "center_x_in": 19.5, "center_y_in": 1.25, "elevation_in": 8.25, "size_x_in": 39.0, "size_y_in": 2.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_6", "stock": "1x3", "sh3d_piece": 33, "center_x_in": 19.5, "center_y_in": 46.75, "elevation_in": 8.25, "size_x_in": 39.0, "size_y_in": 2.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_2", "stock": "1x3", "sh3d_piece": 34, "center_x_in": 1.25, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 2.5, "size_y_in": 43.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_5", "stock": "1x3", "sh3d_piece": 35, "center_x_in": 37.75, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 2.5, "size_y_in": 43.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_3", "stock": "1x3", "sh3d_piece": 36, "center_x_in": 25.25, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 2.5, "size_y_in": 43.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_4", "stock": "1x3", "sh3d_piece": 37, "center_x_in": 31.5, "center_y_in": 24.0, "elevation_in": 8.25, "size_x_in": 10.0, "size_y_in": 2.5, "size_z_in": 0.75, "angle_deg": 0},
    ],
}
