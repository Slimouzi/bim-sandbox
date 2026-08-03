"""bim-sandbox — **paquet retiré**, shim gelé vers :mod:`bim_core.paths`.

La sandbox de chemins I/O vit dans ``bim-core`` (v0.3.0, ``bim_core.paths``).
``audit-bim-i3f`` et ``ifc-geometry-mcp`` ont migré : ce paquet n'a plus aucun
consommateur et ne recevra plus d'évolution. Il subsiste en ré-exports pour
qu'un call-site externe oublié ne casse pas brutalement.

Nouveau code : importer depuis ``bim_core.paths``. Voir ``README.md``.
"""

from __future__ import annotations

from .paths import (
    ALLOWED_INPUT_EXTENSIONS,
    DEFAULT_EXPORT_DIR,
    DEFAULT_MAX_INPUT_MB,
    UnsafePathError,
    get_export_root,
    input_root,
    max_input_bytes,
    safe_export_dir,
    safe_export_path,
    safe_export_read_path,
    safe_input_path,
    safe_output_path,
)

__all__ = [
    "UnsafePathError",
    "safe_input_path",
    "safe_export_path",
    "safe_export_read_path",
    "safe_export_dir",
    "safe_output_path",
    "get_export_root",
    "input_root",
    "max_input_bytes",
    "ALLOWED_INPUT_EXTENSIONS",
    "DEFAULT_EXPORT_DIR",
    "DEFAULT_MAX_INPUT_MB",
]

__version__ = "0.2.0"
