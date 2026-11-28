# Ajoute au projet QGIS ouvert les températures horaires modélisées (data/temperatures_modelisees.gpkg)
# avec le contrôleur temporel et la même échelle de bleus que la carte web.
# Usage : console Python de QGIS > Afficher l'éditeur > ouvrir ce fichier > Exécuter.
import os
from qgis.core import (Qgis, QgsProject, QgsVectorLayer, QgsVectorLayerTemporalProperties, QgsGraduatedSymbolRenderer,
                       QgsRendererRange, QgsSymbol, QgsDateTimeRange, QgsInterval)
from qgis.PyQt.QtCore import QDateTime, Qt
from qgis.PyQt.QtGui import QColor

# dossier du dépôt : parent du dossier qgis/ (via le script, sinon via le projet QGIS enregistré dans qgis/)
try:
    DOSSIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
except NameError:
    DOSSIER = os.path.dirname(QgsProject.instance().homePath())
GPKG = os.path.join(DOSSIER, 'data', 'temperatures_modelisees.gpkg')
if not os.path.exists(GPKG):
    raise FileNotFoundError(f'GeoPackage introuvable : {GPKG}. Ouvrez qgis/carte_temperature_roya.qgz ou indiquez le dossier du dépôt dans DOSSIER.')
GROUPE = 'Températures modélisées (janvier 2025)'
# classes de 1 °C, couleur au milieu de classe sur la rampe CIELAB de la carte web (0 °C #0b2a55 → 6 °C #8db8e6)
CLASSES = [(0, 1, '#10376b'), (1, 2, '#1b5299'), (2, 3, '#2c6cb4'), (3, 4, '#4484c9'), (4, 5, '#5f9bd8'), (5, 6, '#7faee1')]

projet = QgsProject.instance()
racine = projet.layerTreeRoot()
groupe = racine.findGroup(GROUPE) or racine.insertGroup(0, GROUPE)


def symbologie(couche, ligne):
    plages = []
    for a, b, c in CLASSES:
        s = QgsSymbol.defaultSymbol(couche.geometryType())
        s.setColor(QColor(c))
        if ligne:
            s.setWidth(0.9)
        else:
            s.setSize(3.2)
            s.symbolLayer(0).setStrokeColor(QColor('#ffffff'))
            s.symbolLayer(0).setStrokeWidth(0.5)
        etiquette = f'{a} à {b} °C' + (' (proche du gel)' if b <= 1 else '')
        plages.append(QgsRendererRange(a, b + (0.001 if b == 6 else 0), s, etiquette))
    couche.setRenderer(QgsGraduatedSymbolRenderer('temperature_c', plages))


def temporel(couche):
    tp = couche.temporalProperties()
    tp.setIsActive(True)
    tp.setMode(QgsVectorLayerTemporalProperties.ModeFeatureDateTimeInstantFromField)
    tp.setStartField('datetime')
    tp.setFixedDuration(1)
    try:
        tp.setDurationUnits(Qgis.TemporalUnit.Hours)
    except AttributeError:
        from qgis.core import QgsUnitTypes
        tp.setDurationUnits(QgsUnitTypes.TemporalHours)


for nom, titre, ligne in [('cours_eau_temperature_horaire', 'Cours d\'eau - température horaire modélisée', True),
                          ('capteurs_temperature_horaire', 'Capteurs - température horaire modélisée', False)]:
    for ancien in projet.mapLayersByName(titre):
        projet.removeMapLayer(ancien.id())
    couche = QgsVectorLayer(f'{GPKG}|layername={nom}', titre, 'ogr')
    if not couche.isValid():
        raise RuntimeError(f'Couche invalide : {nom}')
    symbologie(couche, ligne)
    temporel(couche)
    projet.addMapLayer(couche, False)
    groupe.insertLayer(0, couche)

# plage temporelle du projet : 1er janvier 2025 06 h → 3 janvier 2025 12 h (UTC), pas d'une heure
debut = QDateTime.fromString('2025-01-01T06:00:00Z', Qt.ISODate)
fin = QDateTime.fromString('2025-01-03T13:00:00Z', Qt.ISODate)
ts = projet.timeSettings()
ts.setTemporalRange(QgsDateTimeRange(debut, fin))
try:
    ts.setTimeStep(1)
    ts.setTimeStepUnit(Qgis.TemporalUnit.Hours)
except Exception:
    pass
print('Couches ajoutées dans le groupe :', GROUPE)
