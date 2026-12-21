"""Glazed stem wall module, 24 in rise, 48 in long, 6.5 in thick.

OBI names stem walls rise x length x depth, so `2x4x6.5` is 24 in tall and
48 in long. Pieces as placed in the Open Building Institute Sweet Home 3D
model `StemWall_Glazed_(2x4x6.5).sh3d`, in inches, in the model's flat frame
(x along the wall run, y across its rise, z through its thickness), glazing
and 1x2 battens on top. `obi_panels.panel_box` with `layout: stem_wall`
stands it up with the glazing toward -Y.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Stem_Wall_2x4x6_5",
    "document_name": "OBI_Glazed_Stem_Wall_2x4x6_5",
    "units": "in",
    "layout": "stem_wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 24.0,
    "boards": [
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 0, "center_x_in": 24.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 0.75, "center_y_in": 12.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 24.0, "center_y_in": 23.25, "elevation_in": 0.0, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 47.25, "center_y_in": 12.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 16.0, "center_y_in": 12.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 32.0, "center_y_in": 12.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Glazing", "stock": "Glazing", "sh3d_piece": 6, "center_x_in": 24.0, "center_y_in": 12.0, "elevation_in": 5.5, "size_x_in": 48.0, "size_y_in": 24.0, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "1x2", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 0.75, "elevation_in": 5.75, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Bottom", "stock": "1x2", "sh3d_piece": 8, "center_x_in": 24.0, "center_y_in": 23.25, "elevation_in": 5.75, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "1x2", "sh3d_piece": 9, "center_x_in": 0.75, "center_y_in": 12.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "1x2", "sh3d_piece": 10, "center_x_in": 47.25, "center_y_in": 12.0, "elevation_in": 5.75, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 0.75, "angle_deg": 0},
    ],
}
