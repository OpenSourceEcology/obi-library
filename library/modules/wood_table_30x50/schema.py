"""Wood table, 30 x 50 in.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`WoodTable_(30x50x29).sh3d`, in inches, modelled standing (z up).
`obi_panels.panel_box` with `layout: upright` turns the model half a turn
about Z so that the side the model draws at y = 0 faces -Y, origin at the
minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_WoodTable30X50",
    "document_name": "OBI_WoodTable30X50",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 50.0,
    "source_y_min_in": 0.0,
    "source_z_min_in": 0.0,
    "boards": [
        {"name": "Top", "stock": "1/2\" plywood", "sh3d_piece": 0, "center_x_in": 25.0, "center_y_in": 15.0, "elevation_in": 28.5, "size_x_in": 50.0, "size_y_in": 30.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Apron_2", "stock": "1x4", "sh3d_piece": 1, "center_x_in": 25.0, "center_y_in": 0.375, "elevation_in": 25.0, "size_x_in": 47.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Apron_3", "stock": "1x4", "sh3d_piece": 2, "center_x_in": 25.0, "center_y_in": 29.625, "elevation_in": 25.0, "size_x_in": 47.0, "size_y_in": 0.75, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Apron_4", "stock": "1x4", "sh3d_piece": 3, "center_x_in": 1.875, "center_y_in": 15.0, "elevation_in": 25.0, "size_x_in": 0.75, "size_y_in": 28.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Apron_1", "stock": "1x4", "sh3d_piece": 4, "center_x_in": 48.125, "center_y_in": 15.0, "elevation_in": 25.0, "size_x_in": 0.75, "size_y_in": 28.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Cross_Rail_3", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 7.5, "center_y_in": 15.0, "elevation_in": 27.0, "size_x_in": 3.5, "size_y_in": 28.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_Rail_2", "stock": "2x4", "sh3d_piece": 6, "center_x_in": 26.25, "center_y_in": 15.0, "elevation_in": 27.0, "size_x_in": 3.5, "size_y_in": 28.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Cross_Rail_1", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 42.5, "center_y_in": 15.0, "elevation_in": 27.0, "size_x_in": 3.5, "size_y_in": 28.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Leg_3", "stock": "2x4", "sh3d_piece": 8, "center_x_in": 4.0, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 28.5, "angle_deg": 0},
        {"name": "Leg_4", "stock": "2x4", "sh3d_piece": 9, "center_x_in": 4.0, "center_y_in": 28.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 28.5, "angle_deg": 0},
        {"name": "Leg_1", "stock": "2x4", "sh3d_piece": 10, "center_x_in": 46.0, "center_y_in": 1.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 28.5, "angle_deg": 0},
        {"name": "Leg_2", "stock": "2x4", "sh3d_piece": 11, "center_x_in": 46.0, "center_y_in": 28.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 28.5, "angle_deg": 0},
    ],
}
