# python-cli-monorepo

Projet monorepo contenant un petit CLI Python et tests.

Badge CI (après premier run):

[![CI](https://github.com/Enzim3-sudo/python-cli-monorepo/actions/workflows/ci.yml/badge.svg)](https://github.com/Enzim3-sudo/python-cli-monorepo/actions)

## Exécuter les tests localement

Prérequis : Python 3.10+ et git

1. Créer un virtualenv :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Lancer tous les tests (script fourni) :

```bash
./run_all_tests.sh
```

Ou exécuter pytest manuellement :

```bash
PYTHONPATH=. pytest -q --maxfail=1 tests
# et pour le sous-projet
cd copilot-worktrees/python-cli/enzim3-sudo-improved-train
PYTHONPATH=src pytest -q --maxfail=1
```

## CI

Une GitHub Actions workflow exécute les tests sur Python 3.10, 3.11 et 3.12.

## Licence

MIT — voir LICENSE

