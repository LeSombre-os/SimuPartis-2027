from data.baseline import PARAM_DEFINITIONS


def _groupe_mesure(mesure):
    info = PARAM_DEFINITIONS.get(mesure["cible"])
    return info["groupe"] if info else "economie"


def mesure_est_active(mesure, groupes_actifs):
    if groupes_actifs is None:
        return True
    return _groupe_mesure(mesure) in groupes_actifs


def appliquer_mesure(parametres, mesure, premiere_application):
    cible = mesure["cible"]
    if cible not in parametres:
        return True

    valeur = mesure["valeur"]
    type_mesure = mesure["type"]
    recurrent = mesure.get("recurrent", False)

    if not recurrent and not premiere_application:
        return False

    if type_mesure == "set":
        if parametres[cible] < valeur:
            parametres[cible] = valeur
            return True
        return False
    elif type_mesure == "add":
        parametres[cible] += valeur
        return True
    elif type_mesure == "pct":
        parametres[cible] *= (1 + valeur / 100)
        return True
    elif type_mesure == "pct_add":
        parametres[cible] += valeur
        return True
    return False


def appliquer_programme(parametres, programme, annee, groupes_actifs=None):
    impacts = []
    for mesure in programme["mesures"]:
        if not mesure_est_active(mesure, groupes_actifs):
            continue

        premiere_application = mesure["annee_effet"] == annee
        applique = mesure["annee_effet"] <= annee
        if not applique:
            continue

        ancienne_valeur = parametres.get(mesure["cible"])
        a_change = appliquer_mesure(parametres, mesure, premiere_application)
        nouvelle_valeur = parametres.get(mesure["cible"])

        if a_change and ancienne_valeur != nouvelle_valeur:
            impacts.append({
                "nom": mesure["nom"],
                "cible": mesure["cible"],
                "avant": ancienne_valeur,
                "apres": nouvelle_valeur,
                "source": mesure["source"],
            })
    return impacts
