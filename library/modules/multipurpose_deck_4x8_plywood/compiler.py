"""Compiler for multipurpose_deck_4x8_plywood: one solid per piece listed in schema.py."""

from obi_panels import build


def compile(schema, doc):
    return build(schema, doc)
