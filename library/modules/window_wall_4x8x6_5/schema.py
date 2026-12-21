"""Window wall module, 48 in wide, 96 in tall, 6.5 in thick, with a 36 x 60 in
openable window.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Window_(4x8x6.5).sh3d`, in inches. This model is drawn lying flat with the
panel's height along source y and its bottom at y = 96; `source_turn_deg: 270`
turns it into the usual wall frame (x along the height) before
`obi_panels.panel_box` stands it up: X width, Y depth with the exterior face
toward -Y, Z height. The window sits on the exterior face, 24 to 84 in above
the bottom.
"""

SCHEMA = {
    "schema_name": "OBI_Window_Wall_4x8x6_5",
    "document_name": "OBI_Window_Wall_4x8x6_5",
    "units": "in",
    "layout": "wall",
    "exterior_side": "low_z",
    "source_turn_deg": 270,
    "source_y_max_in": 96.0,
    "frame_z_min_in": 0.5,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Window_Unit", "stock": "Window_Openable_(36x60x3.25)", "sh3d_piece": 0, "center_x_in": 24.0, "center_y_in": 42.0, "elevation_in": 0.0, "size_x_in": 36.0, "size_y_in": 60.0, "size_z_in": 3.25, "angle_deg": 0},
        {"name": "Sheathing_Interior_4", "stock": "1/2\" plywood", "sh3d_piece": 1, "center_x_in": 3.0, "center_y_in": 48.0, "elevation_in": 6.0, "size_x_in": 6.0, "size_y_in": 96.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Interior_1", "stock": "1/2\" plywood", "sh3d_piece": 2, "center_x_in": 45.0, "center_y_in": 48.0, "elevation_in": 6.0, "size_x_in": 6.0, "size_y_in": 96.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Interior_3", "stock": "1/2\" plywood", "sh3d_piece": 3, "center_x_in": 24.0, "center_y_in": 6.0, "elevation_in": 6.0, "size_x_in": 36.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Interior_2", "stock": "1/2\" plywood", "sh3d_piece": 4, "center_x_in": 24.0, "center_y_in": 84.0, "elevation_in": 6.0, "size_x_in": 36.0, "size_y_in": 24.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_4", "stock": "1/2\" plywood", "sh3d_piece": 5, "center_x_in": 3.0, "center_y_in": 48.0, "elevation_in": 0.0, "size_x_in": 6.0, "size_y_in": 96.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_1", "stock": "1/2\" plywood", "sh3d_piece": 6, "center_x_in": 45.0, "center_y_in": 48.0, "elevation_in": 0.0, "size_x_in": 6.0, "size_y_in": 96.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_3", "stock": "1/2\" plywood", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 6.0, "elevation_in": 0.0, "size_x_in": 36.0, "size_y_in": 12.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Sheathing_Exterior_2", "stock": "1/2\" plywood", "sh3d_piece": 8, "center_x_in": 24.0, "center_y_in": 84.0, "elevation_in": 0.0, "size_x_in": 36.0, "size_y_in": 24.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6", "sh3d_piece": 9, "center_x_in": 24.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Bottom_Plate", "stock": "2x6", "sh3d_piece": 10, "center_x_in": 24.0, "center_y_in": 95.25, "elevation_in": 0.5, "size_x_in": 48.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x6", "sh3d_piece": 11, "center_x_in": 0.75, "center_y_in": 48.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 93.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6", "sh3d_piece": 12, "center_x_in": 47.25, "center_y_in": 48.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 93.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6", "sh3d_piece": 13, "center_x_in": 5.25, "center_y_in": 48.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 93.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6", "sh3d_piece": 14, "center_x_in": 42.75, "center_y_in": 48.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 93.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Sill", "stock": "2x6", "sh3d_piece": 15, "center_x_in": 24.0, "center_y_in": 72.75, "elevation_in": 0.5, "size_x_in": 36.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Header", "stock": "2x6", "sh3d_piece": 16, "center_x_in": 24.0, "center_y_in": 11.25, "elevation_in": 0.5, "size_x_in": 36.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_6", "stock": "2x6", "sh3d_piece": 17, "center_x_in": 6.75, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_2", "stock": "2x6", "sh3d_piece": 18, "center_x_in": 41.25, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_5", "stock": "2x6", "sh3d_piece": 19, "center_x_in": 6.75, "center_y_in": 84.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_3", "stock": "2x6", "sh3d_piece": 20, "center_x_in": 24.0, "center_y_in": 84.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_1", "stock": "2x6", "sh3d_piece": 21, "center_x_in": 41.25, "center_y_in": 84.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 21.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Cripple_4", "stock": "2x6", "sh3d_piece": 22, "center_x_in": 24.0, "center_y_in": 6.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 9.0, "size_z_in": 5.5, "angle_deg": 0},
    ],
}
