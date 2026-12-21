"""Compiler for glazed_edge_wall_b_48: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
