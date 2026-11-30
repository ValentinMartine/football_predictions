"""Saison de football en cours, au format attendu par chaque source.

Les saisons étaient écrites en dur (« 2025 », « 25/26 ») : à partir d'août 2026, les scripts ne trouvaient plus
aucun match de la saison 2026-27 et vidaient lineups.json et team_power.json.
"""
from __future__ import annotations

from datetime import date

MOIS_BASCULE = 8  # les championnats européens reprennent en août


def annee_debut(jour: date | None = None) -> int:
    jour = jour or date.today()
    return jour.year if jour.month >= MOIS_BASCULE else jour.year - 1


def saison_soccerdata(jour: date | None = None) -> str:
    """soccerdata désigne la saison 2026-27 par « 2026 »."""
    return str(annee_debut(jour))


def saison_sofascore(jour: date | None = None) -> str:
    a = annee_debut(jour)
    return f"{a % 100:02d}/{(a + 1) % 100:02d}"


def saison_libelle(jour: date | None = None) -> str:
    a = annee_debut(jour)
    return f"{a}-{a + 1}"
