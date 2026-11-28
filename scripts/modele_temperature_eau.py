"""Estimation de la température de l'eau à partir de la température de l'air.

Reproduit, avec les seuls fichiers du dépôt, le calage et le contrôle décrits dans le README :

    T_eau(t) = max(0, a + b * L48(t - 2 h) + d * (L4(t - 2 h) - L48(t - 2 h)))

où L48 et L4 sont la température de l'air lissée exponentiellement sur 48 h et sur 4 h.
b = 0,5 et d = 0,12 sont fixés ; a est ajusté par moindres carrés sur les deux stations Hub'Eau.

Entrées : data/references/hubeau_temperature_eau_janvier.csv, data/references/air_open-meteo_capteurs.csv
Contrôle : compare les valeurs recalculées à data/mesures_horaires.csv (arrondi au dixième).

Usage : python scripts/modele_temperature_eau.py          (bibliothèque standard uniquement)
"""
import csv
import math
import os
from collections import defaultdict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(RACINE, 'data', 'references')

A = 2.273                   # ordonnée retenue pour la carte (data/donnees.js → modele.a)
B, D = 0.5, 0.12            # pente sur l'air lissé 48 h, poids de l'écart rapide
TAU_LENT, TAU_RAPIDE, DECALAGE = 48, 4, 2   # heures
DEBUT, PAS = '2025-01-01T06:00', 55         # fenêtre de la carte : 55 pas horaires
# station Hub'Eau → point d'air Open-Meteo et année de mesure en janvier
STATIONS = {'06700260': ('COARAZE', '2025'), '06700075': ('MOULINET', '2024')}


def heure(iso):
    """'2025-01-01T06:00:00Z' ou '2025-01-01 06:26:03' → '2025-01-01T06:00'."""
    return iso.replace(' ', 'T')[:13] + ':00'


def lire_air():
    series = defaultdict(list)  # point → [(heure, t_air)], dans l'ordre chronologique
    with open(os.path.join(REF, 'air_open-meteo_capteurs.csv'), encoding='utf-8') as f:
        for r in csv.DictReader(f):
            series[r['point']].append((heure(r['datetime_utc']), float(r['temperature_air_c'])))
    return {p: sorted(v) for p, v in series.items()}


def lire_eau():
    horaire = defaultdict(lambda: defaultdict(list))  # station → heure → mesures
    with open(os.path.join(REF, 'hubeau_temperature_eau_janvier.csv'), encoding='utf-8') as f:
        for r in csv.DictReader(f):
            horaire[r['code_station']][heure(r['date'] + ' ' + r['heure'])].append(float(r['temperature_c']))
    return {s: {h: sum(v) / len(v) for h, v in hs.items()} for s, hs in horaire.items()}


def lissage(valeurs, tau):
    k, e, out = 1 - math.exp(-1 / tau), valeurs[0], []
    for v in valeurs:
        e += k * (v - e)
        out.append(e)
    return out


def predicteurs(serie):
    """Pour chaque heure : (air lissé 48 h, écart lissé 4 h − 48 h), pris 2 h plus tôt."""
    temps = [t for _, t in serie]
    lent, rapide = lissage(temps, TAU_LENT), lissage(temps, TAU_RAPIDE)
    out = {}
    for i, (h, _) in enumerate(serie):
        j = max(0, i - DECALAGE)
        out[h] = (lent[j], rapide[j] - lent[j])
    return out


def main():
    air, eau = lire_air(), lire_eau()

    # 1. calage de a sur les deux stations (b et d fixés)
    couples = {}
    for code, (point, annee) in STATIONS.items():
        serie = [x for x in air[point] if x[0] >= f'{int(annee) - 1}-12-20' and x[0] < f'{annee}-02-01']
        X = predicteurs(serie)
        couples[code] = [(X[h], y) for h, y in eau[code].items() if h in X]
    residus = [y - B * s - D * f for c in couples.values() for (s, f), y in c]
    print(f'a recalé sur les deux stations : {sum(residus) / len(residus):.3f} ; '
          f'a retenu pour la carte : {A} (b = {B}, d = {D})')
    a = A

    # 2. écart aux mesures, avec le coefficient retenu
    for code, c in couples.items():
        err = [max(0.0, a + B * s + D * f) - y for (s, f), y in c]
        rmse = math.sqrt(sum(e * e for e in err) / len(err))
        print(f'  station {code} ({STATIONS[code][0]}, janv. {STATIONS[code][1]}) : '
              f'{len(err)} h, biais {sum(err) / len(err):+.2f} °C, écart quadratique moyen {rmse:.2f} °C')

    # 3. séries des 18 capteurs sur la fenêtre de la carte, comparées au CSV du dépôt
    publie = {}
    with open(os.path.join(RACINE, 'data', 'mesures_horaires.csv'), encoding='utf-8') as f:
        for r in csv.DictReader(f):
            publie[(r['capteur'], heure(r['datetime']))] = float(r['temperature_c'])
    ecarts, total, toutes = 0, 0, []
    for point in sorted(p for p in air if p.startswith('Cpt_')):
        serie = [x for x in air[point] if x[0] < '2025-02-01']
        X = predicteurs(serie)
        heures = [h for h, _ in serie]
        i0 = heures.index(DEBUT)
        for h in heures[i0:i0 + PAS]:
            s, f = X[h]
            v = round(max(0.0, a + B * s + D * f), 1)
            toutes.append(v)
            total += 1
            ecarts += abs(v - publie.get((point, h), float('nan'))) > 0.051
    print(f'Capteurs : {total} valeurs de {min(toutes)} à {max(toutes)} °C, '
          f'{sum(v < 1 for v in toutes)} sous 1 °C ; écarts avec data/mesures_horaires.csv : {ecarts}')


if __name__ == '__main__':
    main()
