"""Glazed wall module with a 24 in vent at the bottom, 48 in wide, 96 in tall.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Wall_Glazed_Vent_(4x8x6).sh3d`, in inches, in the model's flat frame (x along the panel's height,
y across its width, z through its thickness). `obi_panels.panel_box` stands
the panel up: X width, Y depth with the exterior face toward -Y, Z height,
origin at the bottom-left corner of the framing seen from outside.

This model was drawn face down: the fixed glazing is on the low-z side, so
`exterior_side` is `low_z` and the vent sash sits on the interior face.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Vent_Wall_48",
    "document_name": "OBI_Glazed_Vent_Wall_48",
    "units": "in",
    "layout": "wall",
    "exterior_side": "low_z",
    "frame_z_min_in": 10.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Stud_3", "stock": "2x6", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 10.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 10.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 10.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 10.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 10.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Vent_Header_2", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 24.0, "center_y_in": 12.375, "elevation_in": 10.0, "size_x_in": 1.5, "size_y_in": 21.75, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Vent_Header_1", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 24.0, "center_y_in": 35.625, "elevation_in": 10.0, "size_x_in": 1.5, "size_y_in": 21.75, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 7, "center_x_in": 60.0, "center_y_in": 24.0, "elevation_in": 9.75, "size_x_in": 72.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "1x2", "sh3d_piece": 8, "center_x_in": 60.0, "center_y_in": 0.75, "elevation_in": 9.0, "size_x_in": 69.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "1x2", "sh3d_piece": 9, "center_x_in": 60.0, "center_y_in": 47.25, "elevation_in": 9.0, "size_x_in": 69.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "1x2", "sh3d_piece": 10, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 9.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Middle", "stock": "1x2", "sh3d_piece": 11, "center_x_in": 24.75, "center_y_in": 24.0, "elevation_in": 9.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Right", "stock": "1x4", "sh3d_piece": 12, "center_x_in": 12.0, "center_y_in": 1.75, "elevation_in": 9.25, "size_x_in": 17.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Left", "stock": "1x4", "sh3d_piece": 13, "center_x_in": 12.0, "center_y_in": 46.25, "elevation_in": 9.25, "size_x_in": 17.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Bottom", "stock": "1x4", "sh3d_piece": 14, "center_x_in": 1.75, "center_y_in": 24.0, "elevation_in": 9.25, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Frame_Top", "stock": "1x4", "sh3d_piece": 15, "center_x_in": 22.25, "center_y_in": 24.0, "elevation_in": 9.25, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Hinge_Rail", "stock": "1x4", "sh3d_piece": 16, "center_x_in": 26.0, "center_y_in": 24.0, "elevation_in": 15.71, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.789, "angle_deg": 0},
        {"name": "Vent_Hinge_Strip", "stock": "Plywood", "sh3d_piece": 17, "center_x_in": 26.0, "center_y_in": 24.0, "elevation_in": 15.5, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.263, "angle_deg": 0},
        {"name": "Vent_Glazing", "stock": "glazing", "sh3d_piece": 18, "center_x_in": 12.0, "center_y_in": 24.0, "elevation_in": 15.5, "size_x_in": 24.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Vent_Sash_Top", "stock": "1x4", "sh3d_piece": 19, "center_x_in": 22.25, "center_y_in": 24.0, "elevation_in": 15.75, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Sash_Bottom", "stock": "1x4", "sh3d_piece": 21, "center_x_in": 1.75, "center_y_in": 24.0, "elevation_in": 15.75, "size_x_in": 3.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Sash_Left", "stock": "1x4", "sh3d_piece": 22, "center_x_in": 12.0, "center_y_in": 46.25, "elevation_in": 15.75, "size_x_in": 17.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Vent_Sash_Right", "stock": "1x4", "sh3d_piece": 23, "center_x_in": 12.0, "center_y_in": 1.75, "elevation_in": 15.75, "size_x_in": 17.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
    ],
}
