"""Shim de compatibilité — l'implémentation vit dans :mod:`bim_core.paths`.

**Retiré.** La sandbox de chemins a été migrée *verbatim* dans ``bim-core``
(v0.3.0) : un seul socle first-party au lieu de deux, et plus de package dont la
seule raison d'être est un module de 280 lignes. Ce module ne contient plus
aucune logique — uniquement des ré-exports. Les deux MCP consommateurs
(``audit-bim-i3f``, ``ifc-geometry-mcp``) ont basculé leurs imports ; ce shim
est gelé.

Les objets exposés ici **sont** ceux de ``bim_core.paths`` (identité préservée,
pas des copies) : ``except bim_sandbox.UnsafePathError`` attrape bien ce que
lève ``bim_core.paths``, et inversement. Aucun changement de comportement.

Nouveau code : importer depuis ``bim_core.paths``.
"""

from __future__ import annotations

from bim_core.paths import (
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
