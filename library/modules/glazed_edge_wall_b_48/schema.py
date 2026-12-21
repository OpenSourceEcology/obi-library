"""Glazed edge wall module B, 48 in wide, 96 in tall, from OBI's 2015
Modular Greenhouse System.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`GH_Wall_Glazed_Edge_B.sh3d`, in inches, in the model's flat frame (x
along the panel's height, y across its width, z through its thickness). The
glazing covers 42.5 in of the width and leaves a strip of framing bare along
one edge, with an extra stud at the glazing's edge. `obi_panels.panel_box`
stands the panel up with the glazing toward -Y.
"""

SCHEMA = {
    "schema_name": "OBI_Glazed_Edge_Wall_B_48",
    "document_name": "OBI_Glazed_Edge_Wall_B_48",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.0,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Bottom_Plate", "stock": "2x6 (h)", "sh3d_piece": 0, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6 (h)", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x6 (h)", "sh3d_piece": 2, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6 (h)", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6 (h)", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 41.75, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6 (h)", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 21.25, "elevation_in": 0.0, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Glazing", "stock": "glazing", "sh3d_piece": 6, "center_x_in": 48.0, "center_y_in": 21.25, "elevation_in": 5.5, "size_x_in": 96.0, "size_y_in": 42.5, "size_z_in": 0.25, "angle_deg": 0},
        {"name": "Batten_Left", "stock": "2x1 (h)", "sh3d_piece": 7, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 5.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Right", "stock": "2x1 (h)", "sh3d_piece": 8, "center_x_in": 48.0, "center_y_in": 41.75, "elevation_in": 5.5, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Bottom", "stock": "2x1 (h)", "sh3d_piece": 9, "center_x_in": 0.75, "center_y_in": 21.25, "elevation_in": 5.5, "size_x_in": 1.5, "size_y_in": 39.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Batten_Top", "stock": "2x1 (h)", "sh3d_piece": 10, "center_x_in": 95.25, "center_y_in": 21.25, "elevation_in": 5.5, "size_x_in": 1.5, "size_y_in": 39.5, "size_z_in": 0.75, "angle_deg": 0},
    ],
}
