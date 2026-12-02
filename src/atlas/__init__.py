"""Backward-compatible `python -m atlas` entrypoint."""

from atomistic_studio.catalog import (
    ROOT,
    build_catalog_bundle,
    csv_text,
    parse_catalog,
    select_records,
)

__all__ = ["ROOT", "build_catalog_bundle", "csv_text", "parse_catalog", "select_records"]
