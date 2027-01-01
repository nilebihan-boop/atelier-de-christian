#!/bin/bash
# Reconstruit ../index.html puis contrôle toutes les chaînes de cotes.
set -eo pipefail
cd "$(dirname "$0")"
python3 v6a.py
python3 v6b.py
python3 v6c.py
python3 v6d.py
python3 v6e.py
python3 v6f.py
python3 v6g.py
python3 v6h.py
python3 v6i.py
python3 v6j.py
python3 v6k.py
python3 v6l.py
python3 v6m.py
python3 v6n.py
python3 v6o.py
python3 v6p.py
python3 v6q.py
python3 v6r.py
python3 v6s.py
python3 v6t.py
python3 v6u.py
node g6.js geo
node --check _all.js
echo "Terminé : index.html reconstruit"
