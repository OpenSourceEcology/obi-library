"""Multipurpose loft, 96 x 96 x 87.25 in, with 76 in clearance under the platform.

Pieces as placed in the Open Building Institute Sweet Home 3D model
`Loft_8x8.sh3d`, in inches, modelled standing (z up). The model places
the platform as two `LoftPlatform` pieces, each a Multipurpose Deck module;
`platform_1_boards` and `platform_2_boards` are the boards of the
`multipurpose_deck_4x8_plywood` entry, moved by `platform_*_offset_in` to
where the loft model puts those pieces. The same model also holds the canopy
(`loft_canopy_8x8`) and the loft wall (`loft_wall`), which are separate
entries. `obi_panels.panel_box` with `layout: upright` places the model with
its source y = 0 side toward -Y, origin at the minimum corner.
"""

SCHEMA = {
    "schema_name": "OBI_Loft_8x8",
    "document_name": "OBI_Loft_8x8",
    "units": "in",
    "layout": "upright",
    "source_x_max_in": 96.0,
    "source_y_min_in": 0.0,
    "source_z_min_in": 0.0,
    "boards": [
        {"name": "Post_3", "stock": "4x4", "sh3d_piece": 2, "center_x_in": 3.25, "center_y_in": 3.25, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 3.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Mid_Post_3", "stock": "2x4", "sh3d_piece": 3, "center_x_in": 3.25, "center_y_in": 46.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Post_4", "stock": "4x4", "sh3d_piece": 4, "center_x_in": 3.25, "center_y_in": 92.75, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 3.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Mid_Post_4", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 3.25, "center_y_in": 49.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Post_1", "stock": "4x4", "sh3d_piece": 6, "center_x_in": 92.75, "center_y_in": 3.25, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 3.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Mid_Post_1", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 92.75, "center_y_in": 46.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Post_2", "stock": "4x4", "sh3d_piece": 8, "center_x_in": 92.75, "center_y_in": 92.75, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 3.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Mid_Post_2", "stock": "2x4", "sh3d_piece": 9, "center_x_in": 92.75, "center_y_in": 49.5, "elevation_in": 0.0, "size_x_in": 3.5, "size_y_in": 1.5, "size_z_in": 79.5, "angle_deg": 0},
        {"name": "Guard_Board_3", "stock": "1x8", "sh3d_piece": 10, "center_x_in": 48.0, "center_y_in": 95.625, "elevation_in": 80.0, "size_x_in": 96.0, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 0},
        {"name": "Guard_Cleat_3", "stock": "2x2", "sh3d_piece": 11, "center_x_in": 48.0, "center_y_in": 94.5, "elevation_in": 80.0, "size_x_in": 94.5, "size_y_in": 1.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Guard_Board_1", "stock": "1x8", "sh3d_piece": 12, "center_x_in": 95.625, "center_y_in": 59.625, "elevation_in": 80.0, "size_x_in": 71.25, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 270},
        {"name": "Guard_Cleat_1", "stock": "2x2", "sh3d_piece": 13, "center_x_in": 94.5, "center_y_in": 58.85, "elevation_in": 80.0, "size_x_in": 1.5, "size_y_in": 69.75, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Guard_Board_4", "stock": "1x8", "sh3d_piece": 14, "center_x_in": 0.375, "center_y_in": 48.0, "elevation_in": 80.0, "size_x_in": 94.5, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 270},
        {"name": "Guard_Cleat_4", "stock": "2x2", "sh3d_piece": 15, "center_x_in": 1.5, "center_y_in": 48.0, "elevation_in": 80.0, "size_x_in": 1.5, "size_y_in": 91.5, "size_z_in": 1.5, "angle_deg": 0},
        {"name": "Guard_Board_2", "stock": "1x8", "sh3d_piece": 16, "center_x_in": 48.0, "center_y_in": 0.375, "elevation_in": 80.0, "size_x_in": 96.0, "size_y_in": 0.75, "size_z_in": 7.25, "angle_deg": 180},
        {"name": "Guard_Cleat_2", "stock": "2x2", "sh3d_piece": 17, "center_x_in": 48.375, "center_y_in": 1.5, "elevation_in": 80.0, "size_x_in": 95.25, "size_y_in": 1.5, "size_z_in": 1.5, "angle_deg": 180},
    ],
    "platform_1_offset_in": [0.0, 0.0, 76.0],
    "platform_1_sh3d_piece": 0,
    "platform_1_boards": [
        {"name": "Platform_1_Rim_Side_1", "stock": "2x4", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Rim_Side_2", "stock": "2x4", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Rim_End_2", "stock": "2x4", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Rim_End_1", "stock": "2x4", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_7", "stock": "2x4", "sh3d_piece": 4, "center_x_in": 12.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_4", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_2", "stock": "2x4", "sh3d_piece": 6, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_6", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_5", "stock": "2x4", "sh3d_piece": 8, "center_x_in": 36.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_3", "stock": "2x4", "sh3d_piece": 9, "center_x_in": 60.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Joist_1", "stock": "2x4", "sh3d_piece": 10, "center_x_in": 84.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_1_Plywood_Top", "stock": "1/2\" plywood", "sh3d_piece": 11, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
    "platform_2_offset_in": [0.0, 48.0, 76.0],
    "platform_2_sh3d_piece": 1,
    "platform_2_boards": [
        {"name": "Platform_2_Rim_Side_1", "stock": "2x4", "sh3d_piece": 0, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Rim_Side_2", "stock": "2x4", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.0, "size_x_in": 96.0, "size_y_in": 1.5, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Rim_End_2", "stock": "2x4", "sh3d_piece": 2, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Rim_End_1", "stock": "2x4", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_7", "stock": "2x4", "sh3d_piece": 4, "center_x_in": 12.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_4", "stock": "2x4", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_2", "stock": "2x4", "sh3d_piece": 6, "center_x_in": 72.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_6", "stock": "2x4", "sh3d_piece": 7, "center_x_in": 24.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_5", "stock": "2x4", "sh3d_piece": 8, "center_x_in": 36.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_3", "stock": "2x4", "sh3d_piece": 9, "center_x_in": 60.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Joist_1", "stock": "2x4", "sh3d_piece": 10, "center_x_in": 84.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 1.5, "size_y_in": 45.0, "size_z_in": 3.5, "angle_deg": 0},
        {"name": "Platform_2_Plywood_Top", "stock": "1/2\" plywood", "sh3d_piece": 11, "center_x_in": 48.0, "center_y_in": 24.0, "elevation_in": 3.5, "size_x_in": 96.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
    ],
}
