# bim-sandbox — ⚠️ DÉPRÉCIÉ (shim uniquement)

**Ce package ne contient plus aucune implémentation.** La sandbox de chemins I/O
a été migrée *verbatim* dans [`bim-core`](https://github.com/Slimouzi/bim-core)
à partir de la **v0.3.0** (module `bim_core.paths`). `bim-sandbox` n'est plus
qu'une couche de ré-exports, maintenue le temps que les MCP consommateurs
(`audit-bim-i3f`, `ifc-geometry-mcp`) basculent leurs imports.

## Migration

```python
# avant
from bim_sandbox import safe_input_path, safe_export_path, UnsafePathError

# après
from bim_core.paths import safe_input_path, safe_export_path, UnsafePathError
```

L'API publique est **inchangée** (mêmes noms, mêmes signatures, même
comportement), et les objets ré-exportés **sont** ceux de `bim_core.paths` :
`bim_sandbox.UnsafePathError is bim_core.paths.UnsafePathError`. Un `except`
posé d'un côté attrape ce que lève l'autre — la migration peut donc se faire
module par module, sans big bang.

## Statut

| | |
|---|---|
| Dernière version avec implémentation propre | `0.1.0` |
| Première version shim | `0.2.0` (dépend de `bim-core>=0.3.0,<0.4`) |
| Retrait prévu | une fois `audit-bim-i3f` et `ifc-geometry-mcp` migrés |

Aucune évolution fonctionnelle ne sera faite ici : tout correctif ou ajout va
dans `bim_core.paths`.

## API (rappel — cf. `bim_core.paths` pour la doc de référence)

- `safe_input_path(path, *, profile="audit"|"ifc", allowed_extensions=None)`
- `safe_export_path` / `safe_export_read_path` / `safe_export_dir`
- `safe_output_path(name, *, overwrite=False)`
- `UnsafePathError(ValueError)`
- `get_export_root` / `input_root` / `max_input_bytes`
- `ALLOWED_INPUT_EXTENSIONS` / `DEFAULT_EXPORT_DIR` / `DEFAULT_MAX_INPUT_MB`

Contrat d'environnement inchangé : `AUDIT_INPUT_DIR`, `AUDIT_OUTPUT_DIR`
(défaut `./out`), `AUDIT_MAX_INPUT_MB` (défaut 50).

## Installation (dev)

```bash
# bim-core n'est pas publié sur PyPI : le préinstaller depuis son tag.
pip install "git+https://github.com/Slimouzi/bim-core.git@bim-core-v0.3.0"
pip install -e /path/to/bim-sandbox
```
