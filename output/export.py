import csv
import json
import os


def exporter_csv(resultats, parametres_def, chemin="output/simulation.csv"):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        header = ["Parti", "Année"] + list(parametres_def.keys())
        writer.writerow(header)
        for parti_id, historique in resultats.items():
            for annee, etat in enumerate(historique):
                ligne = [parti_id, annee] + [etat.get(k, "") for k in parametres_def.keys()]
                writer.writerow(ligne)
    return chemin


def exporter_json(resultats, parametres_def, chemin="output/simulation.json"):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    data = {}
    for parti_id, historique in resultats.items():
        data[parti_id] = []
        for annee, etat in enumerate(historique):
            entry = {"annee": annee}
            for k in parametres_def.keys():
                entry[k] = etat.get(k, None)
            data[parti_id].append(entry)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return chemin


def exporter_prompt_llm(resultats, parametres_def, parti_id, chemin=None):
    historique = resultats[parti_id]
    lignes = []
    lignes.append(f"Simulation du programme {parti_id} sur {len(historique)-1} ans")
    lignes.append(f"{'Paramètre':<25} | {'An 0':>10} {'-> An '+str(len(historique)-1):>10} {'Variation':>10}")
    lignes.append("-" * 60)
    for k, info in parametres_def.items():
        v0 = historique[0].get(k, 0)
        vn = historique[-1].get(k, 0)
        if isinstance(v0, (int, float)) and isinstance(vn, (int, float)):
            delta = vn - v0
            signe = "+" if delta > 0 else ""
            lignes.append(f"{info['label']:<25} | {v0:>10.1f} {vn:>10.1f} {signe}{delta:>+9.1f}")
    texte = "\n".join(lignes)

    if chemin:
        os.makedirs(os.path.dirname(chemin), exist_ok=True)
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte)
    return texte
