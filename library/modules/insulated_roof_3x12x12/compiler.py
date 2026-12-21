"""Compiler for insulated_roof_3x12x12: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
