"""Door frame wall module with its glazed door leaf, 48 in wide, 96 in tall.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Door_Frame_(4x8x6).sh3d`, in inches, in the model's flat frame (x along the panel's height,
y across its width, z through its thickness). `obi_panels.panel_box` stands
the panel up: X width, Y depth with the exterior face toward -Y, Z height,
origin at the bottom-left corner of the framing seen from outside.

The door leaf boards come from `Door_Glazed_(4x8x3.5).sh3d` in that model's own
frame; `door_leaf_offset_in` is where the door frame model places the leaf
(its `Door_Glazed` group), so the leaf sits closed in the frame.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Door_Frame_48",
    "document_name": "OBI_Glazed_Door_Frame_48",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Jamb_Left", "stock": "2x6 (h)", "sh3d_piece": 7, "center_x_in": 40.0, "center_y_in": 4.25, "elevation_in": 1.0, "size_x_in": 77.0, "size_y_in": 5.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Jamb_Right", "stock": "2x6", "sh3d_piece": 8, "center_x_in": 40.0, "center_y_in": 43.75, "elevation_in": 1.0, "size_x_in": 77.0, "size_y_in": 5.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Sill_Stop", "stock": "2x2", "sh3d_piece": 9, "center_x_in": 2.25, "center_y_in": 24.0, "elevation_in": 1.0, "size_x_in": 1.5, "size_y_in": 34.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Head_Stop", "stock": "2x2", "sh3d_piece": 10, "center_x_in": 79.25, "center_y_in": 24.0, "elevation_in": 1.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Header", "stock": "2x6", "sh3d_piece": 11, "center_x_in": 80.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Transom_Glazing", "stock": "glazing", "sh3d_piece": 12, "center_x_in": 88.0, "center_y_in": 24.0, "elevation_in": 5.5, "size_x_in": 16.0, "size_y_in": 48.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Casing_Left", "stock": "1x4", "sh3d_piece": 13, "center_x_in": 40.75, "center_y_in": 3.25, "elevation_in": 0.0, "size_x_in": 78.5, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Casing_Right", "stock": "1x4", "sh3d_piece": 14, "center_x_in": 40.75, "center_y_in": 44.75, "elevation_in": 0.0, "size_x_in": 78.5, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "1x2", "sh3d_piece": 15, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Header", "stock": "1x2", "sh3d_piece": 16, "center_x_in": 80.75, "center_y_in": 24.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "1x2", "sh3d_piece": 17, "center_x_in": 88.0, "center_y_in": 0.75, "elevation_in": 5.75, "size_x_in": 13.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "1x2", "sh3d_piece": 18, "center_x_in": 88.0, "center_y_in": 47.25, "elevation_in": 5.75, "size_x_in": 13.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
    ],
    "door_leaf_offset_in": [3.75, 7.75, 0.0],
    "door_leaf_boards": [
        {"name": "Door_Stile_1", "stock": "2x2", "sh3d_piece": 0, "center_x_in": 37.0, "center_y_in": 0.25, "elevation_in": 1.0, "size_x_in": 71.0, "size_y_in": 1.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Door_Stile_2", "stock": "2x2", "sh3d_piece": 1, "center_x_in": 37.0, "center_y_in": 32.25, "elevation_in": 1.0, "size_x_in": 71.0, "size_y_in": 1.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Door_Rail_Top", "stock": "2x2", "sh3d_piece": 2, "center_x_in": 73.25, "center_y_in": 16.25, "elevation_in": 1.0, "size_x_in": 1.5, "size_y_in": 33.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Door_Rail_Bottom", "stock": "2x2", "sh3d_piece": 3, "center_x_in": 0.75, "center_y_in": 16.25, "elevation_in": 1.0, "size_x_in": 1.5, "size_y_in": 33.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Door_Rail_Middle", "stock": "2x4", "sh3d_piece": 4, "center_x_in": 39.0, "center_y_in": 16.25, "elevation_in": 1.0, "size_x_in": 3.5, "size_y_in": 30.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Door_Glazing", "stock": "glazing", "sh3d_piece": 5, "center_x_in": 37.0, "center_y_in": 16.25, "elevation_in": 0.75, "size_x_in": 74.0, "size_y_in": 33.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Door_Foam_Right", "stock": "foam strip", "sh3d_piece": 6, "center_x_in": 37.0, "center_y_in": 34.0, "elevation_in": 0.75, "size_x_in": 78.0, "size_y_in": 2.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Door_Foam_Left", "stock": "foam strip", "sh3d_piece": 7, "center_x_in": 37.0, "center_y_in": -1.5, "elevation_in": 0.75, "size_x_in": 78.0, "size_y_in": 2.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Door_Foam_Top", "stock": "foam strip", "sh3d_piece": 8, "center_x_in": 75.0, "center_y_in": 16.25, "elevation_in": 0.75, "size_x_in": 2.0, "size_y_in": 33.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Door_Foam_Bottom", "stock": "foam strip", "sh3d_piece": 9, "center_x_in": -1.0, "center_y_in": 16.25, "elevation_in": 0.75, "size_x_in": 2.0, "size_y_in": 33.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Door_Trim_Left", "stock": "1x4", "sh3d_piece": 10, "center_x_in": 37.0, "center_y_in": -0.75, "elevation_in": 0.0, "size_x_in": 78.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Door_Trim_Right", "stock": "1x4", "sh3d_piece": 11, "center_x_in": 37.0, "center_y_in": 33.25, "elevation_in": 0.0, "size_x_in": 78.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Door_Trim_Bottom", "stock": "1x4", "sh3d_piece": 12, "center_x_in": -0.25, "center_y_in": 16.25, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 30.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Door_Trim_Top", "stock": "1x4", "sh3d_piece": 13, "center_x_in": 74.25, "center_y_in": 16.25, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 30.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Door_Trim_Middle", "stock": "1x4", "sh3d_piece": 14, "center_x_in": 37.0, "center_y_in": 16.25, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 30.5, "size_z_in": 0.75, "angle_deg": 0},
    ],
}
