"""Insulated stem wall module, 12 in rise, 192 in long, 6.5 in thick.

OBI names stem walls rise x length x depth, so `1x16x6.5` is 12 in tall and
192 in long. Pieces as placed in the Open Building Institute Sweet Home 3D
model `StemWall_Insulated_(1x16x6.5).sh3d`, in inches, in the model's flat
frame (x along the wall run, y across its rise, z through its thickness).
`obi_panels.panel_box` with `layout: stem_wall` stands it up: X along the run,
Y depth with the exterior face toward -Y, Z up, origin at the bottom-left
corner of the framing seen from outside.
"""

SCHEMA = {
    "schema_name": "OBI_Insulated_Stem_Wall_1x16x6_5",
    "document_name": "OBI_Insulated_Stem_Wall_1x16x6_5",
    "units": "in",
    "layout": "stem_wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.5,
    "frame_depth_in": 5.5,
    "panel_width_in": 192.0,
    "panel_height_in": 12.0,
    "boards": [
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 0, "center_x_in": 96.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 1, "center_x_in": 0.75, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 2, "center_x_in": 96.0, "center_y_in": 11.25, "elevation_in": 0.5, "size_x_in": 192.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x6", "sh3d_piece": 3, "center_x_in": 48.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 4, "center_x_in": 16.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6", "sh3d_piece": 5, "center_x_in": 32.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_5", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 64.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_6", "stock": "2x6", "sh3d_piece": 7, "center_x_in": 80.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_7", "stock": "2x6", "sh3d_piece": 8, "center_x_in": 96.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_8", "stock": "2x6", "sh3d_piece": 9, "center_x_in": 112.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_9", "stock": "2x6", "sh3d_piece": 10, "center_x_in": 128.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_10", "stock": "2x6", "sh3d_piece": 11, "center_x_in": 144.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_11", "stock": "2x6", "sh3d_piece": 12, "center_x_in": 160.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_12", "stock": "2x6", "sh3d_piece": 13, "center_x_in": 176.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_13", "stock": "2x6", "sh3d_piece": 14, "center_x_in": 191.25, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_1", "stock": "1/2 plywood", "sh3d_piece": 15, "center_x_in": 48.0, "center_y_in": 6.0, "elevation_in": 6.0, "size_x_in": 96.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_2", "stock": "1/2 plywood", "sh3d_piece": 16, "center_x_in": 144.0, "center_y_in": 6.0, "elevation_in": 6.0, "size_x_in": 96.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Interior_1", "stock": "1/2 plywood", "sh3d_piece": 17, "center_x_in": 48.0, "center_y_in": 6.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Interior_2", "stock": "1/2 plywood", "sh3d_piece": 18, "center_x_in": 144.0, "center_y_in": 6.0, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
