# Ajoute au projet QGIS ouvert les températures journalières modélisées de 2023
# (data/temperatures_journalieres_2023.gpkg) avec le contrôleur temporel et la même
# échelle divergente que la carte web (bleu froid, gris à 10 °C, rouge chaud).
# Usage : console Python de QGIS > Afficher l'éditeur > ouvrir ce fichier > Exécuter.
import os
from qgis.core import (Qgis, QgsProject, QgsVectorLayer, QgsVectorLayerTemporalProperties, QgsGraduatedSymbolRenderer,
                       QgsRendererRange, QgsSymbol, QgsDateTimeRange, QgsMarkerSymbol, QgsSingleSymbolRenderer)
from qgis.PyQt.QtCore import QDateTime, Qt
from qgis.PyQt.QtGui import QColor

# dossier du dépôt : parent du dossier qgis/ (via le script, sinon via le projet QGIS enregistré dans qgis/)
try:
    DOSSIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
except NameError:
    DOSSIER = os.path.dirname(QgsProject.instance().homePath())
GPKG = os.path.join(DOSSIER, 'data', 'temperatures_journalieres_2023.gpkg')
if not os.path.exists(GPKG):
    raise FileNotFoundError(f'GeoPackage introuvable : {GPKG}. Ouvrez qgis/carte_temperature_roya.qgz ou indiquez le dossier du dépôt dans DOSSIER.')
GROUPE = 'Températures modélisées 2023 (jour par jour)'
ANCIENS = ['Températures modélisées (janvier 2025)']
# moyenne journalière, classes de 3 °C entre les deux seuils ; couleur au milieu de classe sur la rampe CIELAB de la carte web
CLASSES = [(0, 1, '#193b77', 'Sous 1 °C : proche du gel'), (1, 4, '#2156a2', None), (4, 7, '#558cc8', None),
           (7, 10, '#a7bdd1', None), (10, 13, '#d9b18f', None), (13, 16, '#ce6c36', None),
           (16, 19, '#a42d15', None), (19, 40, '#6c1515', 'Au-dessus de 19 °C : stress thermique')]

projet = QgsProject.instance()
racine = projet.layerTreeRoot()
groupe = racine.findGroup(GROUPE) or racine.insertGroup(0, GROUPE)
# ancienne version (janvier 2025) : on retire ses couches horaires, on garde les autres (bassins…) dans le nouveau groupe
for nom in ANCIENS:
    g = racine.findGroup(nom)
    if g:
        for n in g.findLayers():
            if 'temperatures_modelisees.gpkg' in n.layer().source():
                projet.removeMapLayer(n.layerId())
            else:
                groupe.addChildNode(n.clone())
        racine.removeChildNode(g)


def symbologie(couche, ligne):
    plages = []
    for a, b, c, nom in CLASSES:
        s = QgsSymbol.defaultSymbol(couche.geometryType())
        s.setColor(QColor(c))
        if ligne:
            s.setWidth(0.9)
        else:
            s.setSize(3.2)
            s.symbolLayer(0).setStrokeColor(QColor('#ffffff'))
            s.symbolLayer(0).setStrokeWidth(0.5)
        plages.append(QgsRendererRange(a, b, s, nom or f'{a} à {b} °C'))
    couche.setRenderer(QgsGraduatedSymbolRenderer('moyenne_c', plages))


def temporel(couche):
    tp = couche.temporalProperties()
    tp.setIsActive(True)
    tp.setMode(QgsVectorLayerTemporalProperties.ModeFeatureDateTimeInstantFromField)
    tp.setStartField('date')
    tp.setFixedDuration(1)
    try:
        tp.setDurationUnits(Qgis.TemporalUnit.Days)
    except AttributeError:
        from qgis.core import QgsUnitTypes
        tp.setDurationUnits(QgsUnitTypes.TemporalDays)


def remplacer(titre, couche):
    for ancien in projet.mapLayersByName(titre):
        projet.removeMapLayer(ancien.id())
    if not couche.isValid():
        raise RuntimeError(f'Couche invalide : {titre}')
    projet.addMapLayer(couche, False)
    groupe.insertLayer(0, couche)


for nom, titre, ligne in [('cours_eau_temperature_journaliere', 'Cours d\'eau - moyenne journalière modélisée', True),
                          ('capteurs_temperature_journaliere', 'Capteurs - moyenne journalière modélisée', False)]:
    couche = QgsVectorLayer(f'{GPKG}|layername={nom}', titre, 'ogr')
    symbologie(couche, ligne)
    temporel(couche)
    remplacer(titre, couche)

# stations Hub'Eau de la zone (mesures réelles en 2023), sans dimension temporelle
stations = QgsVectorLayer(f'{GPKG}|layername=stations_mesure', 'Stations Hub\'Eau (mesure 2023)', 'ogr')
sym = QgsMarkerSymbol.createSimple({'name': 'circle', 'color': '#ffffff', 'outline_color': '#0c1b2e', 'outline_width': '0.6', 'size': '4'})
stations.setRenderer(QgsSingleSymbolRenderer(sym))
remplacer('Stations Hub\'Eau (mesure 2023)', stations)

# plage temporelle du projet : année 2023 (jours UTC), pas d'un jour
debut = QDateTime.fromString('2023-01-01T00:00:00Z', Qt.ISODate)
fin = QDateTime.fromString('2024-01-01T00:00:00Z', Qt.ISODate)
ts = projet.timeSettings()
ts.setTemporalRange(QgsDateTimeRange(debut, fin))
try:
    ts.setTimeStep(1)
    ts.setTimeStepUnit(Qgis.TemporalUnit.Days)
except Exception:
    pass
print('Couches ajoutées dans le groupe :', GROUPE)
