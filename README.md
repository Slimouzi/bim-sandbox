# bim-sandbox — 🪦 RETIRÉ (shim gelé, sans consommateur)

**Ce dépôt est décommissionné.** La sandbox de chemins I/O vit dans
[`bim-core`](https://github.com/Slimouzi/bim-core) depuis la **v0.3.0** (module
`bim_core.paths`, migration *verbatim*). Depuis le **3 août 2026**, plus aucun
projet ne dépend de `bim-sandbox` :

| Consommateur | Migré par | Depuis |
|---|---|---|
| `audit-bim-i3f` | [#149](https://github.com/Slimouzi/audit-bim-i3f/pull/149) | `bim_core.paths` |
| `ifc-geometry-mcp` | [#10](https://github.com/Slimouzi/ifc-geometry-mcp/pull/10) | `bim_core.paths` (v0.5.1) |

Le paquet ne figure plus dans aucun `pyproject.toml`, aucun `uv.lock`, aucun
workflow CI/release, ni dans le garde-fou de cohérence des versions first-party.

## Ce qui reste ici

La `v0.2.0` — un shim de ré-exports de `bim_core.paths`, sans logique propre. Il
est **gelé** : conservé uniquement pour qu'un call-site externe oublié ne casse
pas brutalement. Aucune évolution ne sera faite dans ce dépôt.

- 🚫 pas de correctif ici — tout va dans `bim_core.paths`
- 🚫 pas de nouveau tag
- 🚫 pas de nouvelle dépendance vers `bim-sandbox`

Le tag `bim-sandbox-v0.1.0` (dernière version avec implémentation propre) et
`bim-sandbox-v0.2.0` (shim) restent résolvables : les lockfiles historiques qui
les référencent continuent de fonctionner.

## Migration

```python
# avant
from bim_sandbox import safe_input_path, safe_export_path, UnsafePathError

# après
from bim_core.paths import safe_input_path, safe_export_path, UnsafePathError
```

L'API publique est **identique** — mêmes noms, mêmes signatures, même
comportement — et les objets ré-exportés *sont* ceux de `bim_core.paths`
(`bim_sandbox.UnsafePathError is bim_core.paths.UnsafePathError`). Un simple
remplacement d'import suffit.

Le contrat d'environnement est inchangé : `AUDIT_INPUT_DIR`, `AUDIT_OUTPUT_DIR`
(défaut `./out`), `AUDIT_MAX_INPUT_MB` (défaut 50).

## Historique

| Version | Contenu |
|---|---|
| `0.1.0` | implémentation propre — deux profils historiques `audit` / `ifc` |
| `0.2.0` | shim de ré-exports vers `bim_core.paths` (dépend de `bim-core>=0.3.0,<0.4`) |

Les décisions de parité (profils `audit` / `ifc`, cinq axes de divergence,
pièges P2.1 résolution des relatifs et P2.2 aplatissement de `safe_output_path`)
sont documentées dans `docs/scope-bim-sandbox.md` du dépôt `audit-bim-i3f`, et
restent celles implémentées par `bim_core.paths`.
