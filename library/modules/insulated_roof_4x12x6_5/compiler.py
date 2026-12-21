"""Compiler for insulated_roof_4x12x6_5: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
