"""Plywood wall module with a chicken door opening, 48 in wide, 96 in tall.

Boards as placed in the Open Building Institute Sweet Home 3D model
`Wall_ChickenDoor.sh3d`, in inches, in the model's flat frame (x along the panel's height,
y across its width, z through its thickness). `obi_panels.panel_box` stands
the panel up: X width, Y depth with the exterior face toward -Y, Z height,
origin at the bottom-left corner of the framing seen from outside.

Plywood covers both faces; the side drawn at high z is taken as the exterior.
"""

SCHEMA = {
    "schema_name": "OBI_Chicken_Door_Wall_48",
    "document_name": "OBI_Chicken_Door_Wall_48",
    "units": "in",
    "layout": "wall",
    "exterior_side": "high_z",
    "frame_z_min_in": 0.5,
    "frame_depth_in": 5.5,
    "panel_width_in": 48.0,
    "panel_height_in": 96.0,
    "boards": [
        {"name": "Bottom_Plate", "stock": "2x6 (h)", "sh3d_piece": 0, "center_x_in": 0.75, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_1", "stock": "2x6 (h)", "sh3d_piece": 1, "center_x_in": 48.0, "center_y_in": 0.75, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_4", "stock": "2x6 (h)", "sh3d_piece": 2, "center_x_in": 48.0, "center_y_in": 47.25, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Top_Plate", "stock": "2x6 (h)", "sh3d_piece": 3, "center_x_in": 95.25, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 48.0, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_2", "stock": "2x6 (h)", "sh3d_piece": 4, "center_x_in": 48.0, "center_y_in": 18.0, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Stud_3", "stock": "2x6 (h)", "sh3d_piece": 5, "center_x_in": 48.0, "center_y_in": 30.0, "elevation_in": 0.5, "size_x_in": 93.0, "size_y_in": 1.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Chicken_Door_Sill", "stock": "2x6", "sh3d_piece": 6, "center_x_in": 31.25, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 10.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Chicken_Door_Header", "stock": "2x6", "sh3d_piece": 7, "center_x_in": 45.75, "center_y_in": 24.0, "elevation_in": 0.5, "size_x_in": 1.5, "size_y_in": 10.5, "size_z_in": 5.5, "angle_deg": 0},
        {"name": "Plywood_Exterior_Lower", "stock": "Plywood", "sh3d_piece": 8, "center_x_in": 16.0, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 32.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Plywood_Exterior_Upper", "stock": "Plywood", "sh3d_piece": 9, "center_x_in": 70.5, "center_y_in": 24.0, "elevation_in": 6.0, "size_x_in": 51.0, "size_y_in": 48.0, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Plywood_Exterior_Left", "stock": "Plywood", "sh3d_piece": 10, "center_x_in": 38.5, "center_y_in": 9.375, "elevation_in": 6.0, "size_x_in": 13.0, "size_y_in": 18.75, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Plywood_Exterior_Right", "stock": "Plywood", "sh3d_piece": 11, "center_x_in": 38.5, "center_y_in": 38.625, "elevation_in": 6.0, "size_x_in": 13.0, "size_y_in": 18.75, "size_z_in": 0.5, "angle_deg": 0},
        {"name": "Plywood_Interior_Lower", "stock": "Plywood", "sh3d_piece": 12, "center_x_in": 16.0, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 32.0, "size_y_in": 48.0, "size_z_in": 0.522, "angle_deg": 0},
        {"name": "Plywood_Interior_Upper", "stock": "Plywood", "sh3d_piece": 13, "center_x_in": 70.5, "center_y_in": 24.0, "elevation_in": 0.0, "size_x_in": 51.0, "size_y_in": 48.0, "size_z_in": 0.522, "angle_deg": 0},
        {"name": "Plywood_Interior_Left", "stock": "Plywood", "sh3d_piece": 14, "center_x_in": 38.5, "center_y_in": 9.375, "elevation_in": 0.0, "size_x_in": 13.0, "size_y_in": 18.75, "size_z_in": 0.522, "angle_deg": 0},
        {"name": "Plywood_Interior_Right", "stock": "Plywood", "sh3d_piece": 15, "center_x_in": 38.5, "center_y_in": 38.625, "elevation_in": 0.0, "size_x_in": 13.0, "size_y_in": 18.75, "size_z_in": 0.522, "angle_deg": 0},
    ],
}
