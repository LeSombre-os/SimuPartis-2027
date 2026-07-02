REGIONS = {
    "11": {
        "nom": "Île-de-France",
        "capitale": "Paris",
        "pib_mds": 742,
        "population": 12271000,
        "emplois": 6100000,
        "chomage": 7.2,
        "poids_industrie": 0.11,
        "poids_services": 0.87,
        "poids_agriculture": 0.02,
        "specialisation": "Finance, tech, services, sièges sociaux",
    },
    "24": {
        "nom": "Centre-Val de Loire",
        "capitale": "Orléans",
        "pib_mds": 78,
        "population": 2570000,
        "emplois": 1100000,
        "chomage": 8.0,
        "poids_industrie": 0.20,
        "poids_services": 0.76,
        "poids_agriculture": 0.04,
        "specialisation": "Industrie pharma, logistique, agriculture",
    },
    "27": {
        "nom": "Bourgogne-Franche-Comté",
        "capitale": "Dijon",
        "pib_mds": 82,
        "population": 2800000,
        "emplois": 1200000,
        "chomage": 7.8,
        "poids_industrie": 0.22,
        "poids_services": 0.73,
        "poids_agriculture": 0.05,
        "specialisation": "Automobile, agroalimentaire, bois",
    },
    "28": {
        "nom": "Normandie",
        "capitale": "Rouen",
        "pib_mds": 102,
        "population": 3320000,
        "emplois": 1400000,
        "chomage": 8.2,
        "poids_industrie": 0.21,
        "poids_services": 0.74,
        "poids_agriculture": 0.05,
        "specialisation": "Chimie, énergie nucléaire, ports, logistique",
    },
    "32": {
        "nom": "Hauts-de-France",
        "capitale": "Lille",
        "pib_mds": 162,
        "population": 6000000,
        "emplois": 2500000,
        "chomage": 9.5,
        "poids_industrie": 0.19,
        "poids_services": 0.76,
        "poids_agriculture": 0.05,
        "specialisation": "Industrie, transports, logistique, agroalimentaire",
    },
    "44": {
        "nom": "Grand Est",
        "capitale": "Strasbourg",
        "pib_mds": 172,
        "population": 5550000,
        "emplois": 2400000,
        "chomage": 7.9,
        "poids_industrie": 0.22,
        "poids_services": 0.74,
        "poids_agriculture": 0.04,
        "specialisation": "Automobile, chimie, agroalimentaire, logistique",
    },
    "52": {
        "nom": "Pays de la Loire",
        "capitale": "Nantes",
        "pib_mds": 140,
        "population": 3850000,
        "emplois": 1750000,
        "chomage": 7.1,
        "poids_industrie": 0.19,
        "poids_services": 0.77,
        "poids_agriculture": 0.04,
        "specialisation": "Aéronautique, agroalimentaire, numérique",
    },
    "53": {
        "nom": "Bretagne",
        "capitale": "Rennes",
        "pib_mds": 110,
        "population": 3380000,
        "emplois": 1500000,
        "chomage": 7.0,
        "poids_industrie": 0.16,
        "poids_services": 0.79,
        "poids_agriculture": 0.05,
        "specialisation": "Agroalimentaire, naval, numérique, tourisme",
    },
    "75": {
        "nom": "Nouvelle-Aquitaine",
        "capitale": "Bordeaux",
        "pib_mds": 185,
        "population": 6050000,
        "emplois": 2600000,
        "chomage": 7.6,
        "poids_industrie": 0.14,
        "poids_services": 0.82,
        "poids_agriculture": 0.04,
        "specialisation": "Aéronautique, agroalimentaire, tourisme, vin",
    },
    "76": {
        "nom": "Occitanie",
        "capitale": "Toulouse",
        "pib_mds": 178,
        "population": 5980000,
        "emplois": 2500000,
        "chomage": 8.5,
        "poids_industrie": 0.14,
        "poids_services": 0.82,
        "poids_agriculture": 0.04,
        "specialisation": "Aéronautique, spatial, numérique, tourisme",
    },
    "84": {
        "nom": "Auvergne-Rhône-Alpes",
        "capitale": "Lyon",
        "pib_mds": 282,
        "population": 8100000,
        "emplois": 3700000,
        "chomage": 7.3,
        "poids_industrie": 0.18,
        "poids_services": 0.79,
        "poids_agriculture": 0.03,
        "specialisation": "Industrie, chimie, numérique, services, tourisme",
    },
    "93": {
        "nom": "Provence-Alpes-Côte d'Azur",
        "capitale": "Marseille",
        "pib_mds": 180,
        "population": 5100000,
        "emplois": 2200000,
        "chomage": 9.2,
        "poids_industrie": 0.12,
        "poids_services": 0.85,
        "poids_agriculture": 0.03,
        "specialisation": "Tourisme, logistique, énergie, recherche",
    },
    "94": {
        "nom": "Corse",
        "capitale": "Ajaccio",
        "pib_mds": 11,
        "population": 350000,
        "emplois": 130000,
        "chomage": 8.8,
        "poids_industrie": 0.08,
        "poids_services": 0.88,
        "poids_agriculture": 0.04,
        "specialisation": "Tourisme, agriculture, BTP",
    },
}

GEOJSON_URL = "https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/regions.geojson"


def get_pib_total():
    return sum(r["pib_mds"] for r in REGIONS.values())


def get_population_totale():
    return sum(r["population"] for r in REGIONS.values())


def get_poids_region(code):
    return REGIONS[code]["pib_mds"] / get_pib_total()


def get_chomage_moyen():
    pop_active = sum(r["population"] * 0.48 for r in REGIONS.values())
    chomeurs = sum(r["chomage"] / 100 * r["emplois"] * 1.0 for r in REGIONS.values())
    return chomeurs / (pop_active / 100)
