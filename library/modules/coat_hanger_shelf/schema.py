"""Coat hanger with shelf.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`CoatHanger w_ Shelf.sh3d`, in inches, modelled standing (z up).
`obi_panels.panel_box` with `layout: upright` turns the model half a turn
about Z so that the side the model draws at y = 0 faces -Y, origin at the
minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_CoatHangerShelf",
    "document_name": "OBI_CoatHangerShelf",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 60.0,
    "source_y_min_in": 0.0,
    "source_z_min_in": 0.0,
    "boards": [
        {"name": "Back_Board_1", "stock": "1x4", "sh3d_piece": 0, "center_x_in": 30.0, "center_y_in": 0.375, "elevation_in": 0.0, "size_x_in": 60.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Back_Board_2", "stock": "1x4", "sh3d_piece": 1, "center_x_in": 30.0, "center_y_in": 0.375, "elevation_in": 4.0, "size_x_in": 60.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Spacer_3", "stock": "1x2", "sh3d_piece": 2, "center_x_in": 0.375, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 0.75, "size_y_in": 1.5, "size_z_in": 7.5, "angle_deg": 0},
        {"name": "Spacer_2", "stock": "1x2", "sh3d_piece": 3, "center_x_in": 30.0, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 0.75, "size_y_in": 1.5, "size_z_in": 7.5, "angle_deg": 0},
        {"name": "Spacer_1", "stock": "1x2", "sh3d_piece": 4, "center_x_in": 59.625, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 0.75, "size_y_in": 1.5, "size_z_in": 7.5, "angle_deg": 0},
        {"name": "Shelf_Board_1", "stock": "1x4", "sh3d_piece": 5, "center_x_in": 30.0, "center_y_in": 1.75, "elevation_in": 7.5, "size_x_in": 60.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Shelf_Board_2", "stock": "1x4", "sh3d_piece": 6, "center_x_in": 30.0, "center_y_in": 5.75, "elevation_in": 7.5, "size_x_in": 60.0, "size_y_in": 3.5, "size_z_in": 0.75, "angle_deg": 0},
        {"name": "Shelf_Cleat_3", "stock": "1x2", "sh3d_piece": 7, "center_x_in": 0.375, "center_y_in": 3.75, "elevation_in": 8.25, "size_x_in": 0.75, "size_y_in": 7.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Shelf_Cleat_2", "stock": "1x2", "sh3d_piece": 8, "center_x_in": 30.0, "center_y_in": 3.75, "elevation_in": 8.25, "size_x_in": 0.75, "size_y_in": 7.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Shelf_Cleat_1", "stock": "1x2", "sh3d_piece": 9, "center_x_in": 59.625, "center_y_in": 3.75, "elevation_in": 8.25, "size_x_in": 0.75, "size_y_in": 7.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Bracket_2", "stock": "2x4 (45 angle)", "sh3d_piece": 10, "center_x_in": 15.0, "center_y_in": 2.5, "elevation_in": 4.0, "size_x_in": 1.5, "size_y_in": 3.5, "size_z_in": 3.5, "angle_deg": 0, "taper": "y_to_z_max"},
        {"name": "Bracket_1", "stock": "2x4 (45 angle)", "sh3d_piece": 11, "center_x_in": 45.0, "center_y_in": 2.5, "elevation_in": 4.0, "size_x_in": 1.5, "size_y_in": 3.5, "size_z_in": 3.5, "angle_deg": 0, "taper": "y_to_z_max"},
    ],
}
