from data.lfi import LFI_PROGRAM
from data.rn import RN_PROGRAM
from data.ecologistes import ECOLOGISTES_PROGRAM
from data.horizons import HORIZONS_PROGRAM
from data.renaissance import RENAISSANCE_PROGRAM
from data.lr import LR_PROGRAM
from data.reconquete import RECONQUETE_PROGRAM
from data.pcf import PCF_PROGRAM
from data.nouvelle_energie import NOUVELLE_ENERGIE_PROGRAM

PARTIS = {
    "lfi": {
        "nom": "La France Insoumise",
        "couleur": "#CC4125",
        "candidat": "Jean-Luc Mélenchon",
        "programme": LFI_PROGRAM,
    },
    "rn": {
        "nom": "Rassemblement National",
        "couleur": "#1A1A5E",
        "candidat": "Jordan Bardella / Marine Le Pen",
        "programme": RN_PROGRAM,
    },
    "ecologistes": {
        "nom": "Les Écologistes",
        "couleur": "#3D9B4F",
        "candidat": "Marine Tondelier",
        "programme": ECOLOGISTES_PROGRAM,
    },
    "horizons": {
        "nom": "Horizons",
        "couleur": "#0066CC",
        "candidat": "Édouard Philippe",
        "programme": HORIZONS_PROGRAM,
    },
    "renaissance": {
        "nom": "Renaissance",
        "couleur": "#FFB300",
        "candidat": "Gabriel Attal",
        "programme": RENAISSANCE_PROGRAM,
    },
    "lr": {
        "nom": "Les Républicains",
        "couleur": "#1A5C9E",
        "candidat": "Bruno Retailleau",
        "programme": LR_PROGRAM,
    },
    "reconquete": {
        "nom": "Reconquête",
        "couleur": "#800080",
        "candidat": "Éric Zemmour",
        "programme": RECONQUETE_PROGRAM,
    },
    "pcf": {
        "nom": "Parti Communiste Français",
        "couleur": "#E00000",
        "candidat": "Fabien Roussel",
        "programme": PCF_PROGRAM,
    },
    "nouvelle_energie": {
        "nom": "Nouvelle Énergie",
        "couleur": "#00A6F0",
        "candidat": "David Lisnard",
        "programme": NOUVELLE_ENERGIE_PROGRAM,
    },
}


def get_partis_disponibles():
    return list(PARTIS.keys())


def get_info_parti(parti_id):
    return PARTIS[parti_id]
