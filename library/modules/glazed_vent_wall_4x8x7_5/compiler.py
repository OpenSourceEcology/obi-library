"""Compiler for glazed_vent_wall_4x8x7_5: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
