# Governance

This repository is a sibling library of
[vcs-library](https://github.com/OpenSourceEcology/vcs-library). It follows the
same pattern: small, owned libraries, each with the same entry structure and
the same validator contract, checked by vcs-library's `libtools` package.

It holds the wall and roof panels of the Open Building Institute aquaponic
greenhouse. They use their own construction assumptions (2x6 frames, twin-wall
polycarbonate glazing, 1x2 battens), so they live here rather than in
vcs-library.

## Ownership

Every entry lists `owner: Open Source Ecology`, the maintainer of the
conversion, and `provenance.author: Open Building Institute`, the author of the
design. Design changes to an entry go through its owner.

## Provenance

The original Sweet Home 3D models and instruction decks are preserved unchanged
under `upstream/`, with a SHA-256, Google Drive id and linking page for each
file in [upstream/obi-2026-12-20/SOURCES.md](upstream/obi-2026-12-20/SOURCES.md).
Each entry's `schema.py` records, for every board, which piece of the source
model it came from (`sh3d_piece`). Where an entry departs from its source, the
departure is listed under `known_issues` in its `meta.yaml`.

## Licensing

CC-BY-SA-4.0, with attribution to the Open Building Institute. See
[LICENSE.md](LICENSE.md).
