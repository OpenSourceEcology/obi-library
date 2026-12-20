"""Compiler for glazed_roof_vent_4x16: one Part::Box per board listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
