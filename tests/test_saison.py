from datetime import date

from src.saison import annee_debut, saison_libelle, saison_soccerdata, saison_sofascore


def test_la_saison_bascule_en_aout():
    # cas réel : le 30/11/2026, les scripts demandaient encore 2025-26 et ne trouvaient aucun match
    assert annee_debut(date(2026, 11, 30)) == 2026
    assert annee_debut(date(2026, 7, 31)) == 2025
    assert annee_debut(date(2026, 8, 1)) == 2026
    assert annee_debut(date(2027, 1, 15)) == 2026


def test_formats_par_source():
    d = date(2026, 11, 30)
    assert saison_soccerdata(d) == "2026"
    assert saison_sofascore(d) == "26/27"
    assert saison_libelle(d) == "2026-2027"
    assert saison_sofascore(date(2099, 9, 1)) == "99/00"
