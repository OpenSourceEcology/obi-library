"""Compiler for loft_wall: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
