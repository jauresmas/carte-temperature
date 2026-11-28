"""Température de l'eau en 2023, estimée à partir de la température de l'air.

Reproduit, avec les seuls fichiers du dépôt, le calage, la validation et les séries de la carte :

    x(t)  = S(t) + c (M(t) - S(t))                     air lissé : S sur 336 h (2 semaines), M sur 48 h
    a(z)  = alpha + g (z - 0,8)                        z : altitude en km
    T_eau = max(0, mu + (a(z) - mu) / (1 + exp(gamma (beta - x))) + d F(t) + e (z - 0,8))

S, M et F = R - M (R lissé sur 4 h) sont des moyennes mobiles exponentielles de l'air, décalées de 3 h.
C'est le modèle logistique de Mohseni (1998), complété d'un terme d'altitude et d'un terme jour/nuit.

Entrées (data/references/) :
    stations_hubeau.csv                 les 19 stations Hub'Eau, leur groupe et leur altitude
    hubeau_temperature_eau_calage.csv   mesures horaires retenues après contrôle (journées d'au moins 20 h)
    air_open-meteo.csv                  air horaire à 2 m (ERA5) aux 18 capteurs et aux stations
Sorties (data/) :
    validation_stations.csv, temperatures_horaires_2023.csv, temperatures_journalieres_2023.csv,
    stations_mesure_2023.csv ; avec --web, aussi horaire_2023.js et la partie « modele » de donnees.js.

Usage : python scripts/modele_temperature_eau.py [--web] [--sortie DOSSIER]
Dépendances : numpy, scipy.
"""
import argparse
import csv
import json
import os
from collections import defaultdict

import numpy as np
from scipy.optimize import least_squares
from scipy.signal import lfilter

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(RACINE, 'data', 'references')

TAU_LENT, TAU_MOYEN, TAU_RAPIDE, RETARD = 336, 48, 4, 3          # heures
NOMS = ['alpha', 'mu', 'beta', 'gamma', 'd', 'c', 'e', 'g']
DEPART = [25, 0, 14, 0.1, 0.3, 0.5, 0, 0]
BORNES = ([5, -2, -5, 0.02, 0, 0, -10, -30], [45, 6, 35, 2, 1, 1, 10, 30])
SEUIL_FROID, SEUIL_CHAUD = 1.0, 19.0
ERREUR, ERREUR_HAUTE, ALTITUDE_HAUTE = 1.5, 2.5, 1500             # incertitude retenue (°C, m)
ANNEE = '2023'
ZONE = {'06700075': 'la Bévéra à Moulinet', '06700070': 'la Roya à Breil-sur-Roya'}


# ---------- lecture ----------
def lire_air():
    air = {}
    with open(os.path.join(REF, 'air_open-meteo.csv'), encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            a = air.setdefault(r['point'], {'alt': float(r['altitude_m']), 'time': [], 't': []})
            a['time'].append(r['datetime_utc']); a['t'].append(float(r['temperature_air_c']))
    return air


def lire_stations():
    with open(os.path.join(REF, 'stations_hubeau.csv'), encoding='utf-8') as fh:
        return {r['code_station']: r for r in csv.DictReader(fh)}


def lire_calage(air):
    cal = defaultdict(lambda: {'i': [], 'eau': []})
    index = {}
    with open(os.path.join(REF, 'hubeau_temperature_eau_calage.csv'), encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            code = r['code_station']
            if code not in index:
                index[code] = {t: k for k, t in enumerate(air[code]['time'])}
            cal[code]['i'].append(index[code][r['datetime_utc']]); cal[code]['eau'].append(float(r['temperature_c']))
    return cal


# ---------- modèle ----------
def ema(x, tau):
    k = 1 - np.exp(-1 / tau)
    y, _ = lfilter([k], [1, -(1 - k)], x, zi=[(1 - k) * x[0]])
    return y


def decale(x, lag):
    return np.concatenate([np.full(lag, x[0]), x[:-lag]]) if lag else x


def variables(temps):
    t = np.asarray(temps, float)
    s = decale(ema(t, TAU_LENT), RETARD); m = decale(ema(t, TAU_MOYEN), RETARD)
    return s, m, decale(ema(t, TAU_RAPIDE), RETARD) - m


def predire(p, s, m, f, z_km):
    alpha, mu, beta, gamma, d, c, e, g = p
    x = s + c * (m - s); a = alpha + g * (z_km - 0.8)
    return np.maximum(mu + (a - mu) / (1 + np.exp(gamma * (beta - x))) + d * f + e * (z_km - 0.8), 0)


def caler(codes, air, cal, st):
    """Moindres carrés, chaque station pesant autant quel que soit son nombre d'heures."""
    X = []
    for c in codes:
        i = np.array(cal[c]['i']); s, m, f = variables(air[c]['t']); n = len(i)
        X.append((s[i], m[i], f[i], np.full(n, float(st[c]['altitude_m']) / 1000), np.array(cal[c]['eau']), np.full(n, 1 / np.sqrt(n))))
    s, m, f, z, y, w = [np.concatenate([x[k] for x in X]) for k in range(6)]
    return least_squares(lambda p: w * (predire(p, s, m, f, z) - y), x0=DEPART, bounds=BORNES).x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--web', action='store_true', help='réécrit aussi data/horaire_2023.js et data/donnees.js')
    ap.add_argument('--sortie', default=os.path.join(RACINE, 'data'))
    arg = ap.parse_args()
    os.makedirs(arg.sortie, exist_ok=True)
    air, st = lire_air(), lire_stations()
    cal = lire_calage(air)
    calage = [c for c in cal if st[c]['utilisee_pour_le_calage'] == 'oui']

    P = caler(calage, air, cal, st)
    print('paramètres :', {k: round(float(v), 4) for k, v in zip(NOMS, P)})

    # validation : chaque station estimée par un modèle calé sans elle
    val, sans = [], {}
    for code in cal:
        p = sans[code] = caler([c for c in calage if c != code], air, cal, st)
        s, m, f = variables(air[code]['t']); i = np.array(cal[code]['i']); y = np.array(cal[code]['eau'])
        yh = predire(p, s, m, f, float(st[code]['altitude_m']) / 1000)[i]
        j = np.array([air[code]['time'][k][:10] for k in i]); u = np.unique(j)
        jm = np.array([y[j == d].mean() for d in u]); jp = np.array([yh[j == d].mean() for d in u])
        jx = np.array([y[j == d].max() for d in u]); jpx = np.array([yh[j == d].max() for d in u])
        val.append(dict(code=code, nom=st[code]['nom'], groupe=st[code]['groupe'], altitude_m=int(st[code]['altitude_m']), jours=len(u),
                        calage='oui' if code in calage else 'non',
                        ecart_journalier_c=round(float(np.sqrt(np.mean((jp - jm) ** 2))), 2),
                        ecart_horaire_c=round(float(np.sqrt(np.mean((yh - y) ** 2))), 2),
                        biais_c=round(float(np.mean(yh - y)), 2),
                        max_mesure_c=round(float(y.max()), 1), max_estime_c=round(float(yh.max()), 1),
                        jours_sup19_mesure=int((jx > SEUIL_CHAUD).sum()), jours_sup19_estime=int((jpx > SEUIL_CHAUD).sum())))
        print(f"  {val[-1]['nom']:24} écart journalier {val[-1]['ecart_journalier_c']:.2f} °C  biais {val[-1]['biais_c']:+.2f}")
    with open(os.path.join(arg.sortie, 'validation_stations.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(val[0])); w.writeheader(); w.writerows(val)

    # séries horaires 2023 aux capteurs (modèle complet) et aux stations de la zone (modèle calé sans elles)
    cpts = sorted(k for k in air if k.startswith('Cpt_'))
    t = air[cpts[0]]['time']; i0 = t.index(f'{ANNEE}-01-01T00:00:00Z'); i1 = t.index(f'{ANNEE}-12-31T23:00:00Z') + 1
    temps = t[i0:i1]; H = len(temps)
    eau = {}
    for c in cpts:
        s, m, f = variables(air[c]['t'])
        eau[c] = np.round(predire(P, s, m, f, air[c]['alt'] / 1000)[i0:i1], 1)
    stations = {}
    for code, nom in ZONE.items():
        s, m, f = variables(air[code]['t'])
        est = np.round(predire(sans[code], s, m, f, float(st[code]['altitude_m']) / 1000)[i0:i1], 1)
        mes = [None] * H
        for k, v in zip(cal[code]['i'], cal[code]['eau']):
            if i0 <= k < i1: mes[k - i0] = round(v, 1)
        stations[code] = {'nom': nom, 'estime': est.tolist(), 'mesure': mes}

    with open(os.path.join(arg.sortie, f'temperatures_horaires_{ANNEE}.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['capteur', 'datetime_utc', 'temperature_eau_c', 'temperature_air_c', 'altitude_m'])
        for c in cpts:
            e, a = eau[c].tolist(), air[c]['t'][i0:i1]
            for k in range(H): w.writerow([c, temps[k], e[k], a[k], int(air[c]['alt'])])
    with open(os.path.join(arg.sortie, f'temperatures_journalieres_{ANNEE}.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['capteur', 'date', 'moyenne_c', 'minimum_c', 'maximum_c', 'sous_1c', 'sur_19c'])
        for c in cpts:
            e = eau[c].reshape(-1, 24)
            for d in range(e.shape[0]):
                mn, mx = float(e[d].min()), float(e[d].max())
                w.writerow([c, temps[d * 24][:10], round(float(e[d].mean()), 1), round(mn, 1), round(mx, 1), int(mn < SEUIL_FROID), int(mx > SEUIL_CHAUD)])
    with open(os.path.join(arg.sortie, f'stations_mesure_{ANNEE}.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(['code_station', 'station', 'datetime_utc', 'mesure_c', 'estime_c'])
        for code, s in stations.items():
            for k in range(H): w.writerow([code, s['nom'], temps[k], '' if s['mesure'][k] is None else s['mesure'][k], s['estime'][k]])
    for c in cpts:
        print(f"  {c} {int(air[c]['alt']):>5} m  {eau[c].min():4.1f} à {eau[c].max():4.1f} °C, moyenne {eau[c].mean():4.1f}")

    if arg.web:
        dix = lambda arr: [None if v is None else int(round(v * 10)) for v in arr]
        hj = {'unite': 'dixiemes_de_degre', 'capteurs': {c: dix(eau[c].tolist()) for c in cpts},
              'stations': {code: {'estime': dix(s['estime']), 'mesure': dix(s['mesure'])} for code, s in stations.items()}}
        with open(os.path.join(arg.sortie, f'horaire_{ANNEE}.js'), 'w', encoding='utf-8') as fh:
            fh.write('window.HORAIRE = ' + json.dumps(hj, separators=(',', ':')) + ';\n')
        chemin = os.path.join(RACINE, 'data', 'donnees.js')
        txt = open(chemin, encoding='utf-8').read(); D = json.loads(txt[txt.index('{'):txt.rindex('}') + 1])
        V = {x['code']: x for x in val}
        D['modele'].update({'parametres': {k: round(float(v), 4) for k, v in zip(NOMS, P)},
                            'validation': {x['code']: {k: x[k] for k in ('nom', 'groupe', 'altitude_m', 'jours', 'calage', 'ecart_journalier_c', 'biais_c')} for x in val}})
        for ftr in D['stations']['features']:
            pr = ftr['properties']; pr.update(ecart_journalier_c=V[pr['code']]['ecart_journalier_c'], biais_c=V[pr['code']]['biais_c'],
                                              heures_mesurees=sum(v is not None for v in stations[pr['code']]['mesure']))
        with open(os.path.join(arg.sortie, 'donnees.js'), 'w', encoding='utf-8') as fh:
            fh.write('window.DONNEES = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
        print('fichiers de la carte web réécrits')


if __name__ == '__main__':
    main()
