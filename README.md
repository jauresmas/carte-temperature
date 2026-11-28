# Températures des cours d'eau : Roya, Bévéra, côtiers mentonnais

Carte web interactive de la température de l'eau sur 22 tronçons de cours d'eau des Alpes-Maritimes, **jour par jour et heure par heure sur toute l'année 2023**. Elle suit deux enjeux : le **froid** (eau sous 1 °C, proche du gel) et la **chaleur** (eau au-dessus de 19 °C, stress thermique pour la truite fario).

**Voir la carte en ligne : https://jauresmas.github.io/carte-temperature/**

![L'année 2023 défile : les cours d'eau passent du bleu de l'hiver au rouge de l'été ; à droite, la courbe annuelle du cours d'eau suivi et sa marge d'incertitude](docs/animation.gif)

> **Données modélisées.** Il n'existe pas de mesures des 18 capteurs pour 2023. Les températures de l'eau sont estimées à partir de la température de l'air, avec un modèle calé sur 16 stations de mesure réelles et vérifié station par station (voir « Températures : modèle et précision »). Ce sont des ordres de grandeur, pas des mesures. Deux stations de la zone, à Moulinet et à Breil-sur-Roya, ont mesuré en 2023 : la carte permet de comparer, jour par jour, la mesure et l'estimation.

## En bref

- **18 capteurs, 22 tronçons, 5 bassins versants** : Roya amont, Roya médiane, Roya aval, Bévéra, Caréi et côtiers.
- **365 jours, 8 760 heures** : une frise de l'année, puis les 24 heures du jour choisi.
- **Deux seuils** : sous 1 °C, le tronçon passe en tirets blancs ; au-dessus de 19 °C, il prend un halo rouge. Les bassins se teintent selon la part de leurs tronçons hors seuil.
- **Indicateurs de rivière** : jours sous 1 °C, jours au-dessus de 19 °C, plus long épisode, Tmm30j (moyenne des 30 jours consécutifs les plus chauds).
- **Précision affichée** : chaque courbe porte sa marge d'incertitude, ±1,5 °C (±2,5 °C au-dessus de 1 500 m).
- **Aucune compilation** : un seul fichier HTML, MapLibre GL JS et les fonds de l'IGN. Les données sont dans le dépôt.
- **Projet QGIS fourni**, avec le contrôleur temporel réglé jour par jour sur 2023.

## Ouvrir la carte

- **En ligne** : https://jauresmas.github.io/carte-temperature/ (GitHub Pages, voir « Publier la carte »).
- **En local** : double-cliquer sur `index.html`. Une connexion internet est nécessaire pour les fonds IGN, la police et la bibliothèque MapLibre. Les données, elles, sont lues dans le dossier.
- **Ou avec un petit serveur local** :

  ```powershell
  python -m http.server 8765
  ```

  puis ouvrir http://127.0.0.1:8765/

L'adresse garde le jour, l'heure et le cours d'eau affichés, par exemple `index.html#d=235&h=14&c=Cpt_16` (24 août à 14 h UTC, le Fossan) ou `index.html#d=250&c=06700075` (8 septembre, station de Moulinet). On peut donc partager une situation précise.

## Utilisation

| Action | Comment |
|---|---|
| Lire ou mettre en pause | bouton ▶ ou touche **Espace** : jour par jour, ou heure par heure si une heure est choisie |
| Avancer ou reculer | flèches **←** **→**, ou les boutons de part et d'autre de ▶ |
| Aller à un jour | cliquer ou glisser sur la frise de l'année, ou cliquer sur la courbe annuelle |
| Choisir une heure | les cases 00 à 23 sous la frise ; « Journée » revient à la moyenne du jour |
| Suivre un cours d'eau | cliquer un tronçon ou un capteur sur la carte, ou une ligne de la liste |
| Comparer mesure et estimation | cliquer une station Hub'Eau (rond blanc cerclé de noir) |
| Zoomer sur un bassin | cliquer le nom du bassin dans la colonne de gauche |
| Fond et couches | Plan IGN ou photo aérienne, ombrage du relief, bassins, valeurs, stations, relief 3D |
| Méthode et sources | bouton en haut à droite, ou la pastille « Données modélisées » |

La frise de l'année se lit en deux bandes : en haut, le nombre de capteurs sous 1 °C (bleu) ou au-dessus de 19 °C (rouge) chaque jour ; en bas, la couleur de la moyenne du réseau.

## Contenu du dépôt

| Fichier | Contenu |
|---|---|
| `index.html` | la carte (HTML, CSS et JS dans un seul fichier) |
| `data/donnees.js` | géométries, zone d'étude, stations, paramètres du modèle et précision station par station |
| `data/horaire_2023.js` | les 8 760 valeurs horaires des 18 capteurs et des 2 stations, en dixièmes de degré |
| `data/temperatures_horaires_2023.csv` | 157 680 valeurs : capteur, date et heure UTC, température de l'eau, température de l'air, altitude |
| `data/temperatures_journalieres_2023.csv` | moyenne, minimum et maximum de chaque jour, avec les indicateurs sous 1 °C et au-dessus de 19 °C |
| `data/temperatures_journalieres_2023.gpkg` | couches SIG jour par jour : `cours_eau_temperature_journaliere` (8 030 entités), `capteurs_temperature_journaliere` (6 570) et `stations_mesure`, avec un champ date pour le contrôleur temporel de QGIS |
| `data/stations_mesure_2023.csv` | Moulinet et Breil-sur-Roya heure par heure : mesure Hub'Eau et estimation calée sans la station |
| `data/validation_stations.csv` | précision du modèle pour chacune des 19 stations |
| `data/cours_eau_wgs84.geojson` | 22 tronçons BD TOPO reprojetés en WGS 84, avec leur capteur et leur bassin |
| `data/capteurs_wgs84.geojson` | 18 capteurs |
| `data/bassins_versants_wgs84.geojson` | 5 bassins versants topographiques de la BD TOPO V3 |
| `data/references/` | entrées du modèle : 19 stations Hub'Eau, leurs mesures retenues après contrôle, température de l'air Open-Meteo |
| `data/origine/` | les valeurs d'origine (55 heures de janvier 2025), non retenues |
| `data/sources_ign/` | extraction brute du service WFS de l'IGN (bassins versants de l'emprise) |
| `scripts/modele_temperature_eau.py` | recalcule le modèle à partir de `data/references/` : calage, validation, séries 2023 |
| `docs/` | animation du README et image d'aperçu affichée quand on partage le lien |
| `qgis/carte_temperature_roya.qgz` | projet QGIS (chemins relatifs) |
| `qgis/ajouter_temperatures_modelisees.py` | script PyQGIS : ajoute les couches journalières au projet, avec le contrôleur temporel et la même échelle que la carte |
| `DESIGN.md`, `PRODUCT.md` | système graphique de la carte et intentions du produit (en anglais) |

La première version de la carte (55 heures de janvier 2025) reste disponible dans l'historique Git, sous l'étiquette `v1-janvier-2025`.

## Méthode

1. **Diagnostic de la superposition.** Dans QGIS, la couche des cours d'eau était déclarée en EPSG:4326, alors que ses coordonnées étaient en Lambert-93 (EPSG:2154), avec des X autour de 1 060 000 et des Y autour de 6 330 000. C'est pour cela qu'elle ne se superposait pas aux capteurs.
2. **Correction.** Le système EPSG:2154 a été réattribué à la couche, puis celle-ci a été reprojetée en WGS 84. Contrôle : la distance entre chaque capteur et son tronçon est de 0 m. Les toponymes, encodés deux fois en UTF-8, ont été réparés (« le RÃ©frei » → « le Réfrei »).
3. **Dédoublonnage.** La couche d'origine répétait chaque tronçon une fois par heure. La carte ne garde que la géométrie unique de chaque tronçon et va chercher la série du capteur associé.
4. **Bassins versants.** Source : IGN BD TOPO V3, classe `bassin_versant_topographique`, téléchargée depuis le WFS de la Géoplateforme. Chaque tronçon est rattaché au bassin qui contient la plus grande part de sa longueur. Le contour de la zone d'étude est l'union des 5 bassins.
5. **Températures.** Voir la section suivante.
6. **Symbologie.** Échelle divergente de 0 à 20 °C centrée sur 10 °C, interpolée dans l'espace CIELAB : bleu pour l'eau froide, gris pour l'eau tempérée, rouge pour l'eau chaude. Les deux seuils sont symétriques autour du centre (1 et 19 °C). Les deux bras de l'échelle ont été vérifiés : luminosité régulière et couleurs distinctes pour les principales formes de daltonisme. Les seuils ne reposent pas sur la couleur seule : tirets blancs sous 1 °C, halo rouge au-dessus de 19 °C, pastilles « Proche du gel » et « Stress thermique ».

## Températures : modèle et précision

**Pourquoi un modèle.** Le jeu d'origine ne couvrait que 55 heures de janvier 2025, avec des valeurs invraisemblables (jusqu'à −4,9 °C pour de l'eau liquide, des sauts de 13 °C en une heure). Aucune mesure des capteurs n'existe pour une année entière. En revanche, la température de l'air est connue partout, heure par heure, et la température de l'eau la suit avec du retard et des écarts plus faibles.

**Pourquoi 2023.** C'est l'année où les stations Hub'Eau de la zone ont mesuré : la Bévéra à Moulinet de mai à décembre (228 jours valides) et la Roya à Breil-sur-Roya fin août et septembre (15 jours). Aucune station de la zone n'a mesuré en 2025.

**Données d'entrée.**
- Air : température horaire à 2 m de la réanalyse ERA5 (Open-Meteo), au point et à l'altitude de chaque capteur (de 422 à 1 978 m) et de chaque station.
- Eau : 19 stations Hub'Eau des Alpes-Maritimes et des Alpes-de-Haute-Provence, contrôlées jour par jour : journées d'au moins 20 h, valeurs entre −0,5 et 32 °C, saut horaire de 3 °C au plus, amplitude de 10 °C au plus.

**Modèle.** Courbe en S de Mohseni (1998), complétée d'un terme d'altitude et d'un terme jour/nuit :

```
x(t)   = S(t) + c × (M(t) − S(t))           air lissé sur 2 semaines (S) et sur 2 jours (M)
T_eau  = max(0, µ + (α(z) − µ) / (1 + exp(γ (β − x))) + d × F(t) + e × (z − 0,8))
α(z)   = α + g × (z − 0,8)                  z : altitude en km ; F : écart jour/nuit de l'air
```

avec 3 h de retard. Les huit paramètres sont calés par moindres carrés sur 16 stations, de 14 à 1 454 m d'altitude, chaque station pesant autant. Trois stations de Haute-Provence, au régime karstique ou très ensoleillé, servent seulement au contrôle.

**Validation.** Chaque station est estimée par un modèle calé sans elle. Écart quadratique moyen sur la température journalière :

| Stations | Écart journalier |
|---|---|
| Bévéra à Moulinet (zone, 1 042 m) | 1,0 °C, biais +0,7 °C |
| Roya à Breil-sur-Roya (zone, 158 m) | 1,4 °C, biais −0,4 °C |
| Six stations alpines (Ubaye, Bès, Verdon, Coulomp) | 1,1 à 1,6 °C |
| Tinée et Vésubie | 1,7 et 2,4 °C |
| Six stations côtières, janvier 2025 | 0,6 à 0,9 °C, sauf Esteron et Mourachonne (3,2 et 3,3 °C) |

Le détail est dans `data/validation_stations.csv` et dans la fenêtre « Méthode et sources » de la carte.

**Incertitude et limites.**
- La carte retient ±1,5 °C, et ±2,5 °C au-dessus de 1 500 m : aucune station de calage n'est plus haute, six capteurs sont donc en extrapolation.
- Les pointes d'été des rivières de fond de vallée sont sous-estimées, car l'ensoleillement et les faibles débits ne sont pas pris en compte. À Breil, 10 jours mesurés au-dessus de 19 °C contre 4 estimés, sur 15 jours de mesure ; sur la Tinée, 71 contre 46. Les jours au-dessus de 19 °C affichés sont donc **un minimum**.
- Un jour est compté sous 1 °C si l'eau y passe à au moins une heure : c'est un indicateur de risque, pas une preuve de gel.

**Résultats 2023.**
- Les six torrents au-dessus de 1 600 m (Réfrei, Caïros, Bendola, Bieugne, Levensa, Céva) passent sous 1 °C de 132 à 180 jours, surtout de janvier à mars et en fin d'année, et ne dépassent pas 13,2 °C.
- La Roya, le vallon de Pèvé et le vallon de la Maglia, vers 1 200 m, passent sous 1 °C de 7 à 11 jours.
- Les côtiers mentonnais dépassent 19 °C au moins 6 à 13 jours, en juillet et en août, surtout pendant la vague de chaleur de la seconde quinzaine d'août : le Fossan (13 jours, 20,4 °C au plus), le Caréi (9), le torrent de Gorbio (7), le ruisseau de Pescaïre (6). Le vallon de la Lavina et le Borrigo dépassent 19 °C 2 jours chacun.
- La reproduction du calcul par `scripts/modele_temperature_eau.py` redonne exactement les fichiers publiés.

**Reproduire le calcul** (Python 3 avec numpy et scipy) :

```powershell
python scripts/modele_temperature_eau.py
```

Le script recale le modèle, refait la validation station par station et réécrit les fichiers CSV de `data/`. Avec `--web`, il réécrit aussi les fichiers lus par la carte.

Les GeoPackages d'origine ne sont pas inclus dans le dépôt et n'ont pas été modifiés. Leurs températures sont conservées dans `data/origine/`.

## Projet QGIS

Ouvrir `qgis/carte_temperature_roya.qgz` avec QGIS 3.34 ou plus récent.

- Le groupe « Températures modélisées 2023 (jour par jour) » contient les tronçons et les capteurs, colorés selon la moyenne journalière avec la même échelle que la carte web, les deux stations Hub'Eau et les bassins versants. Ouvrir le panneau **Contrôleur temporel** (Vue › Panneaux) puis lancer l'animation : l'année 2023 et le pas d'un jour sont déjà réglés.
- Le groupe « Carte web - WGS84 corrige » contient les couches corrigées utilisées par la carte web.
- Le projet référence aussi les deux GeoPackages d'origine, qui ne sont pas dans le dépôt. QGIS les signale comme introuvables à l'ouverture : on peut ignorer ces deux couches ou les retirer.
- Pour recréer les couches journalières dans un autre projet, ouvrir `qgis/ajouter_temperatures_modelisees.py` dans l'éditeur de la console Python de QGIS et l'exécuter.

## Publier la carte

La carte est un site statique : GitHub Pages la sert telle quelle.

1. Dans le dépôt GitHub : **Settings › Pages**.
2. **Source** : *Deploy from a branch*. **Branch** : `main`, dossier `/ (root)`. Enregistrer.
3. Après une ou deux minutes, la carte est en ligne à l'adresse `https://<identifiant>.github.io/<nom-du-dépôt>/` (ici https://jauresmas.github.io/carte-temperature/).

## Technologies

- MapLibre GL JS 4.7.1, chargé depuis unpkg.
- IGN Géoplateforme : Plan IGN en tuiles vectorielles, photographies aériennes, estompage du relief.
- Relief 3D : tuiles d'altitude Terrarium.
- Police Source Sans 3 (Google Fonts).
- Préparation des données : QGIS 3.34, GDAL/OGR, Python (numpy, scipy).

## Sources et crédits

- Cours d'eau et bassins versants : © IGN, BD TOPO.
- Fonds : © IGN Géoplateforme (Plan IGN, photographies aériennes, estompage du relief).
- Relief 3D : Terrarium (Mapzen, AWS Open Data).
- Températures de l'eau mesurées : Hub'Eau, API « Température des cours d'eau » (OFB, réseau Naïades), données non qualifiées.
- Température de l'air : Open-Meteo, API historique (réanalyse ERA5, Copernicus).
- Modèle : O. Mohseni, H. G. Stefan et T. R. Erickson, « A nonlinear regression model for weekly stream temperatures », *Water Resources Research*, 1998.
- Rendu : MapLibre GL JS.

## Licence

- **Code** (`index.html`, `scripts/`, `qgis/*.py`) : licence MIT, voir [LICENSE](LICENSE).
- **Données** : chaque jeu garde la licence de sa source.
  - BD TOPO, fonds IGN et données Hub'Eau : Licence Ouverte Etalab 2.0.
  - Température de l'air Open-Meteo : CC BY 4.0. Les températures modélisées en dérivent : citer Open-Meteo en cas de réutilisation.
