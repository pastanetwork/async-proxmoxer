# Extraction de l'API Proxmox VE

Convertit la documentation officielle de l'API en spécification OpenAPI 3.0. La lib s'en sert pour
générer les types de `proxmoxer.PVE`, et les tests pour vérifier les helpers.

## Utilisation

Depuis la racine du dépôt :

```bash
# Dernière version, téléchargée depuis pve.proxmox.com
python api_extraction/extract_and_combine.py

# Copie locale d'apidoc.js, avec la version de Proxmox VE dont elle vient
python api_extraction/extract_and_combine.py apidoc.js 9.3.1
```

| Fichier généré | Contenu |
|----------------|---------|
| `proxmox_api_complete.json` | Spécification OpenAPI 3.0 |
| `API_COVERAGE_ANALYSIS.md` | Part de l'API couverte par les helpers |
| `../proxmoxer/pve.pyi` | Types de la classe `PVE` |
| `../proxmoxer/_pve_names.py` | Noms à tiret de l'API, que Python ne peut pas écrire |

Ces fichiers ne se modifient pas à la main : un test vérifie que les deux derniers correspondent à
la spécification.

## Scripts

- `extract_and_combine.py` lit `apidoc.js` et écrit tous les fichiers.
- `create_stub.py` écrit les types. Il n'utilise que les noms, les types et les chemins, pas les
  descriptions, qui sont sous AGPL-3.0.
- `conformity.py` appelle chaque méthode de chaque helper sans réseau et compare les requêtes
  obtenues avec la spécification.

## Mettre à jour après une nouvelle version de Proxmox VE

```bash
python api_extraction/extract_and_combine.py
git diff --stat
pytest tests/test_api_conformity.py tests/test_pve.py
```

`test_api_conformity.py` donne la liste des helpers que la nouvelle version refuse. Si Proxmox
renvoie un champ que sa documentation oublie, l'ajouter à `UNDOCUMENTED` dans `conformity.py`.

## La spécification

- Un paramètre est obligatoire s'il l'est pour toutes les variantes de l'opération. Ceux qui
  dépendent d'un type (`POST /storage`) sont tous acceptés.
- Les corps de `POST` et `PUT` sont décrits en `application/x-www-form-urlencoded`.
- Les réponses sont décrites dans leur enveloppe `{"data": …}`.
- `net[n]` désigne `net0`, `net1`, etc.

```python
import json

with open("api_extraction/proxmox_api_complete.json", encoding="utf-8") as f:
    api = json.load(f)

start = api["paths"]["/nodes/{node}/qemu/{vmid}/status/start"]["post"]
print(start["summary"], start["tags"])
```

## Licence

Données extraites de la documentation de Proxmox VE (AGPL-3.0).
