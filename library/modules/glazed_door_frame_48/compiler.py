"""Compiler for glazed_door_frame_48: one Part::Box per board listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc, board_groups=(('boards', None), ('door_leaf_boards', 'door_leaf_offset_in')))
