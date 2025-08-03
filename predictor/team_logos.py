import os

LOGO_DIR = 'archive/logos/logos'

TEAM_NAME_TO_CODE = {
    "Albania": "ALB",
    "Andorra": "AND",
    "Austria": "AUT",
    "Belarus": "BLR",
    "Belgium": "BEL",
    "Bosnia and Herzegovina": "BIH",
    "Bulgaria": "BUL",
    "Croatia": "CRO",
    "Cyprus": "CYP",
    "Czech Republic": "CZE",
    "Denmark": "DEN",
    "England": "ENG",
    "Estonia": "EST",
    "Faroe Islands": "FRO",
    "Finland": "FIN",
    "France": "FRA",
    "Georgia": "GEO",
    "Germany": "GER",
    "Gibraltar": "GIB",
    "Greece": "GRE",
    "Hungary": "HUN",
    "Iceland": "ISL",
    "Ireland": "IRL",
    "Israel": "ISR",
    "Italy": "ITA",
    "Kazakhstan": "KAZ",
    "Kosovo": "KVX",
    "Latvia": "LVA",
    "Liechtenstein": "LIE",
    "Lithuania": "LTU",
    "Luxembourg": "LUX",
    "Malta": "MLT",
    "Moldova": "MDA",
    "Montenegro": "MNE",
    "Netherlands": "NED",
    "North Macedonia": "MKD",
    "Northern Ireland": "NIR",
    "Norway": "NOR",
    "Poland": "POL",
    "Portugal": "POR",
    "Republic of Ireland": "IRL",
    "Romania": "ROU",
    "Russia": "RUS",
    "San Marino": "SMR",
    "Scotland": "SCO",
    "Serbia": "SRB",
    "Slovakia": "SVK",
    "Slovenia": "SVN",
    "Spain": "ESP",
    "Sweden": "SWE",
    "Switzerland": "SUI",
    "Turkey": "TUR",
    "Ukraine": "UKR",
    "Wales": "WAL"
}


def get_logo_path(team_name):
    code = TEAM_NAME_TO_CODE.get(team_name)
    if not code:
        return None
    path = os.path.join(LOGO_DIR, f"{code}.png")
    if os.path.exists(path):
        return path
    else:
        return None