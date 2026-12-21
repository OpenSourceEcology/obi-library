"""Compiler for glazed_roof_vent_4x16x9: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
