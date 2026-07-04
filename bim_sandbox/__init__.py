"""bim-sandbox — sandbox de chemins I/O partagée par les MCP.

Infrastructure runtime (filesystem, variables d'env ``AUDIT_*``, racines I/O,
overwrite, exceptions) — **pas** de contrat métier (ceux-ci vivent dans
``bim-core``). Deux profils historiques (``audit`` / ``ifc``) reproduisent le
comportement exact de chaque MCP ; chaque shim active le sien.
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

__version__ = "0.1.0"
