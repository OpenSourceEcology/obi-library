"""Compiler for glazed_vent_wall_48: one Part::Box per board listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
