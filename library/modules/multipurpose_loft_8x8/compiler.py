"""Compiler for multipurpose_loft_8x8: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc, board_groups=(('boards', None), ('platform_1_boards', 'platform_1_offset_in'), ('platform_2_boards', 'platform_2_offset_in')))
