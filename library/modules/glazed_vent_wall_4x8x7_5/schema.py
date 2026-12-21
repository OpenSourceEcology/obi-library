"""Glazed wall module with a sliding vent at the bottom, 48 in wide, 96 in tall.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Wall_Glazed_Vent_(4x8x7.5).sh3d`, in inches, in the model's flat frame (x along the panel's height,
y across its width, z through its thickness). `obi_panels.panel_box` stands
the panel up: X width, Y depth with the exterior face toward -Y, Z height,
origin at the bottom-left corner of the framing seen from outside.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Vent_Wall_4x8x7_5",
    "document_name": "OBI_Glazed_Vent_Wall_4x8x7_5",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 4, "center_x_in": 60.0, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 72.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Vent_Glazing", "stock": "vent glazing", "sh3d_piece": 7, "center_x_in": 22.965, "center_y_in": 24.0, "elevation_in": 5.25, "size_x_in": 26.0, "size_y_in": 45.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Cross_Rail_1", "stock": "2x2", "sh3d_piece": 9, "center_x_in": 24.75, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 1.75, "size_y_in": 43.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Vent_Guide_Left", "stock": "1x2", "sh3d_piece": 10, "center_x_in": 24.0, "center_y_in": 1.875, "elevation_in": 3.5, "size_x_in": 43.5, "size_y_in": 0.75, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Vent_Guide_Right", "stock": "1x2", "sh3d_piece": 11, "center_x_in": 24.0, "center_y_in": 46.125, "elevation_in": 3.5, "size_x_in": 43.5, "size_y_in": 0.75, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Vent_Guide_Bottom", "stock": "1x2", "sh3d_piece": 12, "center_x_in": 1.875, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 0.75, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Screen", "stock": "screen", "sh3d_piece": 13, "center_x_in": 12.0, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 24.0, "size_y_in": 48.0, "size_z_in": 0.125, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "1x2", "sh3d_piece": 14, "center_x_in": 60.75, "center_y_in": 0.75, "elevation_in": 5.75, "size_x_in": 70.5, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "1x2", "sh3d_piece": 15, "center_x_in": 60.75, "center_y_in": 47.25, "elevation_in": 5.75, "size_x_in": 70.5, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "1x2", "sh3d_piece": 16, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Middle", "stock": "2x2", "sh3d_piece": 17, "center_x_in": 24.75, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Vent_Frame_Left", "stock": "1x3", "sh3d_piece": 18, "center_x_in": 12.0, "center_y_in": 1.25, "elevation_in": 5.5, "size_x_in": 19.0, "size_y_in": 2.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Right", "stock": "1x3", "sh3d_piece": 19, "center_x_in": 12.0, "center_y_in": 46.75, "elevation_in": 5.5, "size_x_in": 19.0, "size_y_in": 2.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Bottom", "stock": "1x3", "sh3d_piece": 20, "center_x_in": 1.25, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 2.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Top", "stock": "1x3", "sh3d_piece": 21, "center_x_in": 22.75, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 2.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Cross_Rail_2", "stock": "2x2", "sh3d_piece": 22, "center_x_in": 46.5, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_Rail_3", "stock": "2x2", "sh3d_piece": 23, "center_x_in": 71.25, "center_y_in": 24.0, "elevation_in": 4.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
    ],
}
