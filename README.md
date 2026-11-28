# Températures des cours d'eau : Roya, Bévéra, côtiers mentonnais

Carte web interactive. Elle montre la température horaire de l'eau sur 22 tronçons de cours d'eau des Alpes-Maritimes, du 1er janvier 2025 à 06 h au 3 janvier 2025 à 12 h (UTC), soit 55 heures. Un curseur temporel fait défiler les heures, la couleur des cours d'eau suit la température, et les tronçons sous 1 °C, où l'eau est proche du gel, sont signalés.

**Voir la carte en ligne : https://jauresmas.github.io/carte-temperature/**

![Les 55 heures défilent : les cours d'eau changent de couleur, les torrents d'altitude passent sous 1 °C la nuit du 1er au 2 janvier ; à droite, la courbe du Réfrei et sa marge d'incertitude](docs/animation.gif)

> **Données modélisées.** Les températures du jeu d'origine n'étaient pas vraisemblables pour un mois de janvier. Elles ont été remplacées par une estimation tirée de la température de l'air et calée sur deux stations de mesure réelles (voir « Températures : contrôle et estimation »). Ce sont des ordres de grandeur, pas des mesures.

## En bref

- **18 capteurs, 22 tronçons, 5 bassins versants** : Roya amont, Roya médiane, Roya aval, Bévéra, Caréi et côtiers.
- **Seuil de 1 °C** : sous ce seuil, de la glace peut se former. Le tronçon passe en tirets, son bassin se teinte de bleu et la frise temporelle marque les épisodes.
- **Températures estimées** à partir de la température de l'air (réanalyse ERA5), calées sur deux stations Hub'Eau. Écart quadratique moyen : 1,3 et 1,4 °C, affiché sur la courbe comme marge d'incertitude.
- **Aucune compilation** : un seul fichier HTML, MapLibre GL JS et les fonds de l'IGN. Les données sont dans le dépôt.
- **Projet QGIS fourni**, avec le contrôleur temporel réglé heure par heure.

## Ouvrir la carte

- **En ligne** : https://jauresmas.github.io/carte-temperature/ (GitHub Pages, voir « Publier la carte »).
- **En local** : double-cliquer sur `index.html`. Une connexion internet est nécessaire pour les fonds IGN, la police et la bibliothèque MapLibre. Les données, elles, sont lues dans le dossier.
- **Ou avec un petit serveur local** :

  ```powershell
  python -m http.server 8765
  ```

  puis ouvrir http://127.0.0.1:8765/

L'adresse garde l'heure et le cours d'eau affichés, par exemple `index.html#h=26&c=Cpt_03`. On peut donc partager une situation précise.

## Utilisation

| Action | Comment |
|---|---|
| Lire ou mettre en pause | bouton ▶ ou touche **Espace** |
| Avancer ou reculer d'une heure | flèches **←** **→**, ou les boutons de part et d'autre de ▶ |
| Aller à une heure | cliquer ou glisser sur la frise des 55 heures, ou cliquer sur la courbe |
| Suivre un cours d'eau | cliquer un tronçon ou un capteur sur la carte, ou une ligne de la liste |
| Zoomer sur un bassin | cliquer le nom du bassin dans la colonne de gauche |
| Fond et couches | Plan IGN ou photo aérienne, ombrage du relief, bassins, valeurs, relief 3D |
| Méthode et sources | bouton en haut à droite, ou la pastille « Données modélisées » |

## Contenu du dépôt

| Fichier | Contenu |
|---|---|
| `index.html` | la carte (HTML, CSS et JS dans un seul fichier) |
| `data/donnees.js` | les données lues par la carte : séries horaires, géométries, zone d'étude, paramètres du modèle |
| `data/cours_eau_wgs84.geojson` | 22 tronçons BD TOPO reprojetés en WGS 84, avec leur capteur et leur bassin |
| `data/capteurs_wgs84.geojson` | 18 capteurs |
| `data/bassins_versants_wgs84.geojson` | 5 bassins versants topographiques de la BD TOPO V3 |
| `data/mesures_horaires.csv` | 990 températures horaires modélisées : capteur, date et heure UTC, température de l'eau, température de l'air, altitude |
| `data/temperatures_modelisees.gpkg` | les mêmes valeurs en couches SIG heure par heure : `cours_eau_temperature_horaire` (1 210 entités) et `capteurs_temperature_horaire` (990), avec un champ date-heure pour le contrôleur temporel de QGIS et la valeur d'origine en regard |
| `data/references/` | températures de l'eau des stations Hub'Eau en janvier, température de l'air Open-Meteo aux capteurs et aux deux stations |
| `data/origine/` | les valeurs d'origine, non retenues |
| `data/sources_ign/` | extraction brute du service WFS de l'IGN (bassins versants de l'emprise) |
| `scripts/modele_temperature_eau.py` | recalcule le modèle à partir de `data/references/` et vérifie les 990 valeurs publiées |
| `docs/` | animation du README et image d'aperçu affichée quand on partage le lien |
| `qgis/carte_temperature_roya.qgz` | projet QGIS (chemins relatifs) |
| `qgis/ajouter_temperatures_modelisees.py` | script PyQGIS : ajoute les couches horaires au projet, avec le contrôleur temporel et la même échelle de bleus que la carte |
| `DESIGN.md`, `PRODUCT.md` | système graphique de la carte et intentions du produit (en anglais) |

## Méthode

1. **Diagnostic de la superposition.** Dans QGIS, la couche des cours d'eau était déclarée en EPSG:4326, alors que ses coordonnées étaient en Lambert-93 (EPSG:2154), avec des X autour de 1 060 000 et des Y autour de 6 330 000. C'est pour cela qu'elle ne se superposait pas aux capteurs.
2. **Correction.** Le système EPSG:2154 a été réattribué à la couche, puis celle-ci a été reprojetée en WGS 84. Contrôle : la distance entre chaque capteur et son tronçon est de 0 m. Les toponymes, encodés deux fois en UTF-8, ont été réparés (« le RÃ©frei » → « le Réfrei »).
3. **Dédoublonnage.** La couche d'origine répétait chaque tronçon 55 fois, une fois par heure. La carte ne garde que la géométrie unique de chaque tronçon et va chercher la série horaire du capteur associé.
4. **Bassins versants.** Source : IGN BD TOPO V3, classe `bassin_versant_topographique`, téléchargée depuis le WFS de la Géoplateforme. Chaque tronçon est rattaché au bassin qui contient la plus grande part de sa longueur. Le contour de la zone d'étude est l'union des 5 bassins.
5. **Températures.** Voir la section suivante.
6. **Symbologie.** Échelle séquentielle bleue de 0 à 6 °C, interpolée dans l'espace CIELAB : plus le bleu est foncé, plus l'eau est froide. Sous 1 °C, les tronçons portent des tirets blancs, pour que l'information ne repose pas sur la couleur seule, et leur bassin se teinte de bleu. Pendant la lecture, les couleurs passent en fondu d'une heure à l'autre, mais les valeurs affichées sont toujours les valeurs horaires du jeu de données.

## Températures : contrôle et estimation

**Contrôle des valeurs d'origine.** Comparées aux mesures de janvier des stations voisines, elles n'étaient pas cohérentes :

| | Valeurs d'origine | Stations Hub'Eau en janvier |
|---|---|---|
| Plage | −4,9 à 10 °C | 1,4 à 7,6 °C |
| Variation d'une heure à l'autre | 3,3 °C en moyenne, jusqu'à 13,7 °C | moins de 0,3 °C |
| Montagne et côte | mêmes valeurs partout | plus froid en altitude |

De l'eau liquide ne peut pas être à −4,9 °C, et un cours d'eau ne gagne pas 13 °C en une heure.

**Stations de référence** (Hub'Eau, API « Température des cours d'eau ») :
- Paillon de Contes à Coaraze (574 m), janvier 2025 : de 3,4 à 7,6 °C, moyenne 5,7 °C ;
- Bévéra à Moulinet (voisine du capteur Cpt_12), janvier 2024 : de 1,4 à 5,8 °C, moyenne 3,8 °C.

Les stations de la Roya à Breil, de la Vésubie et de la Tinée n'ont pas de mesures en janvier.

**Estimation.** La température de l'eau suit celle de l'air, avec du retard et des écarts plus faibles. Pour chaque capteur, on prend la température de l'air horaire à 2 m (réanalyse ERA5 via Open-Meteo, à l'altitude du capteur), puis :

```
T_eau = 2,273 + 0,5 × T_air lissée sur 48 h + 0,12 × (T_air lissée sur 4 h − T_air lissée sur 48 h)
```

avec 2 h de retard et un plancher à 0 °C. Les coefficients sont calés sur les deux stations : écart quadratique moyen de 1,3 °C à Coaraze et de 1,4 °C à Moulinet, avec un cycle jour/nuit d'environ 1 °C, comme dans les mesures.

**Incertitude.** La carte trace une marge de ±1,4 °C autour de la courbe du cours d'eau suivi, et l'infobulle de la courbe l'indique avec chaque valeur. Cette marge est du même ordre que l'écart au seuil : une heure affichée sous 1 °C est probable, pas certaine.

**Résultat.** De 0,1 à 5,6 °C sur les 55 heures. Les torrents d'altitude (Réfrei, Levensa, Bieugne, Bendola, Caïros, vers 1 800 à 2 000 m) restent autour de 1 °C et passent sous 1 °C la nuit, surtout dans la nuit du 1er au 2 janvier. La Bévéra et les côtiers mentonnais restent entre 4 et 5,5 °C.

**Reproduire le calcul** (Python 3, bibliothèque standard seulement) :

```powershell
python scripts/modele_temperature_eau.py
```

Le script recale le coefficient sur les deux stations, mesure l'écart aux mesures, recalcule les 990 valeurs des capteurs et les compare à `data/mesures_horaires.csv`. Un nouveau calage donne 2,262 au lieu de 2,273, soit 0,01 °C d'écart.

Les GeoPackages d'origine ne sont pas inclus dans le dépôt et n'ont pas été modifiés. Leurs températures sont conservées dans `data/origine/` et dans le champ `temperature_origine_c` du GeoPackage.

## Projet QGIS

Ouvrir `qgis/carte_temperature_roya.qgz` avec QGIS 3.34 ou plus récent.

- Le groupe « Températures modélisées (janvier 2025) » contient les tronçons et les capteurs heure par heure. Ouvrir le panneau **Contrôleur temporel** (Vue › Panneaux) puis lancer l'animation : la plage du 1er janvier 06 h au 3 janvier 13 h (UTC) et le pas d'une heure sont déjà réglés.
- Le groupe « Carte web - WGS84 corrige » contient les couches corrigées utilisées par la carte web.
- Le projet référence aussi les deux GeoPackages d'origine, qui ne sont pas dans le dépôt. QGIS les signale comme introuvables à l'ouverture : on peut ignorer ces deux couches ou les retirer.
- Pour recréer les couches horaires dans un autre projet, ouvrir `qgis/ajouter_temperatures_modelisees.py` dans l'éditeur de la console Python de QGIS et l'exécuter.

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
- Préparation des données : QGIS 3.34, GDAL/OGR, Python.

## Sources et crédits

- Cours d'eau et bassins versants : © IGN, BD TOPO.
- Fonds : © IGN Géoplateforme (Plan IGN, photographies aériennes, estompage du relief).
- Relief 3D : Terrarium (Mapzen, AWS Open Data).
- Températures de référence : Hub'Eau (OFB, réseau Naïades).
- Température de l'air : Open-Meteo, API historique (réanalyse ERA5, Copernicus).
- Rendu : MapLibre GL JS.

## Licence

- **Code** (`index.html`, `scripts/`, `qgis/*.py`) : licence MIT, voir [LICENSE](LICENSE).
- **Données** : chaque jeu garde la licence de sa source.
  - BD TOPO, fonds IGN et données Hub'Eau : Licence Ouverte Etalab 2.0.
  - Température de l'air Open-Meteo : CC BY 4.0. Les températures modélisées en dérivent : citer Open-Meteo en cas de réutilisation.
