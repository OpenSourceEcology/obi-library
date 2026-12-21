"""Compiler for insulated_stem_wall_1x16x6_5: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
