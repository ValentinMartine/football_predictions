import json

from src.ecriture import ecrire_json_si_non_vide


def test_un_resultat_vide_n_ecrase_pas_les_donnees(tmp_path):
    # cas réel : team_power.json et lineups.json remplacés par des fichiers vides quand la collecte échouait
    f = tmp_path / "team_power.json"
    f.write_text(json.dumps({"teams": [{"team": "A"}]}), encoding="utf-8")
    assert ecrire_json_si_non_vide(f, {"teams": []}, 0) is False
    assert json.loads(f.read_text(encoding="utf-8"))["teams"] == [{"team": "A"}]


def test_un_resultat_non_vide_est_ecrit(tmp_path):
    f = tmp_path / "lineups.json"
    assert ecrire_json_si_non_vide(f, {"m1": {}}, 1) is True
    assert json.loads(f.read_text(encoding="utf-8")) == {"m1": {}}
