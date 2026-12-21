"""Seat with storage.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Seat_w_Storage.sh3d`, in inches, modelled standing (z up).
`obi_panels.panel_box` with `layout: upright` turns the model half a turn
about Z so that the side the model draws at y = 0 faces -Y, origin at the
minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_SeatStorage",
    "document_name": "OBI_SeatStorage",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 72.0,
    "source_y_min_in": 0.0,
    "source_z_min_in": 0.0,
    "boards": [
        {"name": "Side_Board_5", "stock": "1x4", "sh3d_piece": 0, "center_x_in": 36.0, "center_y_in": 0.375, "elevation_in": 0.0, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_13", "stock": "1x4", "sh3d_piece": 1, "center_x_in": 0.375, "center_y_in": 11.0, "elevation_in": 0.0, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_6", "stock": "1x4", "sh3d_piece": 2, "center_x_in": 36.0, "center_y_in": 21.625, "elevation_in": 0.0, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_1", "stock": "1x4", "sh3d_piece": 3, "center_x_in": 71.625, "center_y_in": 11.0, "elevation_in": 0.0, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_7", "stock": "1x4", "sh3d_piece": 4, "center_x_in": 36.0, "center_y_in": 0.375, "elevation_in": 3.5, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_14", "stock": "1x4", "sh3d_piece": 5, "center_x_in": 0.375, "center_y_in": 11.0, "elevation_in": 3.5, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_8", "stock": "1x4", "sh3d_piece": 6, "center_x_in": 36.0, "center_y_in": 21.625, "elevation_in": 3.5, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_2", "stock": "1x4", "sh3d_piece": 7, "center_x_in": 71.625, "center_y_in": 11.0, "elevation_in": 3.5, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_9", "stock": "1x4", "sh3d_piece": 8, "center_x_in": 36.0, "center_y_in": 0.375, "elevation_in": 7.0, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_15", "stock": "1x4", "sh3d_piece": 9, "center_x_in": 0.375, "center_y_in": 11.0, "elevation_in": 7.0, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_10", "stock": "1x4", "sh3d_piece": 10, "center_x_in": 36.0, "center_y_in": 21.625, "elevation_in": 7.0, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_3", "stock": "1x4", "sh3d_piece": 11, "center_x_in": 71.625, "center_y_in": 11.0, "elevation_in": 7.0, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_11", "stock": "1x4", "sh3d_piece": 12, "center_x_in": 36.0, "center_y_in": 0.375, "elevation_in": 10.5, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_16", "stock": "1x4", "sh3d_piece": 13, "center_x_in": 0.375, "center_y_in": 11.0, "elevation_in": 10.5, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_12", "stock": "1x4", "sh3d_piece": 14, "center_x_in": 36.0, "center_y_in": 21.625, "elevation_in": 10.5, "size_x_in": 72.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Side_Board_4", "stock": "1x4", "sh3d_piece": 15, "center_x_in": 71.625, "center_y_in": 11.0, "elevation_in": 10.5, "size_x_in": 0.75, "size_y_in": 20.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Post_5", "stock": "2x4", "sh3d_piece": 16, "center_x_in": 2.5, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Post_6", "stock": "2x4", "sh3d_piece": 17, "center_x_in": 2.5, "center_y_in": 20.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Cross_Rail_3", "stock": "2x4", "sh3d_piece": 18, "center_x_in": 2.5, "center_y_in": 11.0, "elevation_in": 12.5, "size_x_in": 3.5, "size_y_in": 20.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Post_3", "stock": "2x4", "sh3d_piece": 19, "center_x_in": 36.0, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Post_4", "stock": "2x4", "sh3d_piece": 20, "center_x_in": 36.0, "center_y_in": 20.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Cross_Rail_2", "stock": "2x4", "sh3d_piece": 21, "center_x_in": 36.0, "center_y_in": 11.0, "elevation_in": 12.5, "size_x_in": 3.5, "size_y_in": 20.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Post_1", "stock": "2x4", "sh3d_piece": 22, "center_x_in": 69.5, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Post_2", "stock": "2x4", "sh3d_piece": 23, "center_x_in": 69.5, "center_y_in": 20.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 12.5, "angle_deg": 0},
        {"name": "Cross_Rail_1", "stock": "2x4", "sh3d_piece": 24, "center_x_in": 69.5, "center_y_in": 11.0, "elevation_in": 12.5, "size_x_in": 3.5, "size_y_in": 20.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Seat_Top", "stock": "1/2\" plywood", "sh3d_piece": 25, "center_x_in": 36.0, "center_y_in": 11.0, "elevation_in": 14.0, "size_x_in": 72.0, "size_y_in": 22.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Cushion", "stock": "foam", "sh3d_piece": 26, "center_x_in": 36.0, "center_y_in": 11.0, "elevation_in": 14.5, "size_x_in": 72.0, "size_y_in": 22.0, "size_z_in": 4.0, "angle_deg": 0},
    ],
}
