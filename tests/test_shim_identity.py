"""Le shim ré-exporte bim_core.paths **à l'identique** (mêmes objets).

C'est la garantie qui rend la migration incrémentale sûre : un ``except
bim_sandbox.UnsafePathError`` attrape ce que lève ``bim_core.paths``, et un
module déjà migré coexiste avec un module qui ne l'est pas encore.
"""

from __future__ import annotations

import bim_core.paths as core_paths
import bim_sandbox
import bim_sandbox.paths as shim_paths

PUBLIC_API = [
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


def test_package_api_is_core_objects():
    for name in PUBLIC_API:
        assert getattr(bim_sandbox, name) is getattr(core_paths, name), name


def test_submodule_api_is_core_objects():
    for name in PUBLIC_API:
        assert getattr(shim_paths, name) is getattr(core_paths, name), name


def test_all_exports_match_core():
    assert set(bim_sandbox.__all__) == set(PUBLIC_API)
    assert set(shim_paths.__all__) == set(PUBLIC_API)


def test_shim_defines_no_own_logic():
    """Aucune fonction/classe définie *dans* le shim : tout vient de bim-core."""
    own = [
        name
        for name, obj in vars(shim_paths).items()
        if not name.startswith("__")
        and getattr(obj, "__module__", None) == shim_paths.__name__
    ]
    assert own == []


def test_version_is_shim_release():
    assert bim_sandbox.__version__ == "0.2.0"
