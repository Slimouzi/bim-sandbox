# bim-sandbox

Sandbox de chemins I/O partagée par les serveurs MCP BIM (`audit-bim-i3f`,
`ifc-openshell`). Extrait pour supprimer la duplication de `safe_paths.py`.

Infrastructure **runtime** (filesystem, variables d'env `AUDIT_*`, racines I/O,
overwrite, exceptions) — pas de contrat métier (ceux-ci vivent dans `bim-core`).

## API

- `safe_input_path(path, *, profile="audit"|"ifc", allowed_extensions=None)` —
  validation de lecture, **deux profils historiques** :
  - `audit` : base **cwd** + whitelist d'extensions (défaut) + fichier régulier +
    taille max (`AUDIT_MAX_INPUT_MB`).
  - `ifc` : base **`AUDIT_INPUT_DIR`** + existence + extension si fournie.
- `safe_export_path` / `safe_export_read_path` / `safe_export_dir` — écriture
  confinée sous `AUDIT_OUTPUT_DIR` (profil audit ; `..` interdits, pas d'aplatissement).
- `safe_output_path(name, *, overwrite=False)` — profil ifc, **aplatit** vers
  `Path(name).name` ; conserve `FileExistsError` sur écrasement.
- `UnsafePathError(ValueError)` — erreur homogène (compatible `except ValueError`).

## Contrat d'environnement

`AUDIT_INPUT_DIR` (racine lecture, optionnelle), `AUDIT_OUTPUT_DIR` (racine
écriture, défaut `./out`), `AUDIT_MAX_INPUT_MB` (défaut 50). À **aligner** entre
les MCP qui partagent le même dossier.

## Parité

Extrait de `audit-bim-i3f` (référence gelée `legacy-i3f-mcp-v1`) et
`ifc-openshell`. Chaque profil reproduit le comportement historique **exact** de
son MCP (aucune convergence en v0.1.0 — cf. `docs/scope-bim-sandbox.md`).

## Installation (dev)

```bash
pip install -e /path/to/bim-sandbox   # aucune dépendance runtime
```
