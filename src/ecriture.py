"""Écriture des fichiers publiés : une collecte qui ne rapporte rien ne remplace pas les données de la veille."""
from __future__ import annotations

import json
from pathlib import Path


def ecrire_json_si_non_vide(chemin: Path, donnees, nombre: int, indent: int = 1) -> bool:
    if nombre <= 0:
        print(f"  {Path(chemin).name} : collecte vide, fichier existant conservé")
        return False
    Path(chemin).write_text(json.dumps(donnees, ensure_ascii=False, indent=indent), encoding="utf-8")
    return True
