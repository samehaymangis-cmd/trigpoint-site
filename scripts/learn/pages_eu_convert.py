# French, German and Spanish versions of the coordinate conversion pages and the land area calculator.
# Figures are the same worked examples as pages_convert.py (checked in GeoConvert and PROJ 9.8.1 on 2026-12-15).
import pages_convert as C

L3 = ('fr', 'de', 'es')
HOW = {
 'fr': ['Ouvrez GeoConvert avec le bouton ci-dessus (les deux systèmes sont déjà réglés).', 'Collez les colonnes de coordonnées depuis Excel ou importez un fichier CSV ou KML.', 'Vérifiez le résultat et exportez-le en Excel, KML ou DXF.'],
 'de': ['Öffnen Sie GeoConvert über die Schaltfläche oben (beide Systeme sind schon eingestellt).', 'Fügen Sie Koordinatenspalten aus Excel ein oder laden Sie eine CSV- oder KML-Datei hoch.', 'Prüfen Sie das Ergebnis und exportieren Sie es als Excel, KML oder DXF.'],
 'es': ['Abra GeoConvert con el botón de arriba (los dos sistemas ya están configurados).', 'Pegue las columnas de coordenadas desde Excel o suba un archivo CSV o KML.', 'Revise el resultado y expórtelo a Excel, KML o DXF.'],
}
COMMON = {
 'fr': dict(h_sys='Les systèmes', th=('Système', 'Code EPSG'), h_how='Convertir tous vos points en une fois', try_='Essayer cet exemple dans GeoConvert'),
 'de': dict(h_sys='Die Systeme', th=('System', 'EPSG-Code'), h_how='Alle Punkte auf einmal umrechnen', try_='Dieses Beispiel in GeoConvert öffnen'),
 'es': dict(h_sys='Los sistemas', th=('Sistema', 'Código EPSG'), h_how='Convertir todos sus puntos de una vez', try_='Probar este ejemplo en GeoConvert'),
}

TX = {
'convert-wgs84-to-utm': {
 'fr': dict(title='Convertir WGS 84 (latitude/longitude) en UTM en ligne, gratuit', crumb='WGS 84 vers UTM',
   desc='Convertissez la latitude/longitude WGS 84 en coordonnées UTM en ligne et gratuitement : exemple calculé pour Riyad en zone 38N, trouver le numéro de zone et conversion en lot depuis Excel.',
   h1='Convertir la latitude/longitude WGS 84 en UTM', eyebrow='Conversion de coordonnées · gratuit', lead='Trouver la zone UTM, un exemple calculé vérifié avec PROJ, et la conversion de tous vos points en une fois.',
   intro='Le GPS, les téléphones et Google Earth donnent la latitude et la longitude sur WGS 84. Pour dessiner en DAO ou mesurer des distances et des surfaces en mètres, il faut de l’<b>UTM</b>. Numéro de zone = partie entière de ((longitude + 180) ÷ 6) + 1 ; Riyad, à 46,7° E, est en zone 38.',
   h_ex='Exemple calculé : Riyad',
   acc='WGS 84 vers UTM est une simple projection sur le même datum : le calcul ajoute moins d’un millimètre d’erreur. La précision réelle dépend de vos coordonnées d’origine. Cet exemple correspond à la bibliothèque PROJ.',
   sys=(('WGS 84 géographique (lat/lon)', 'EPSG:4326'), ('WGS 84 / UTM zone 38N (centre de l’Arabie saoudite)', 'EPSG:32638')),
   ex=(('Latitude', '24.7136°'), ('Longitude', '46.6753°'), ('Est (UTM 38N)', '669459.622 m'), ('Nord (UTM 38N)', '2734271.672 m')),
   faq=[('Comment trouver ma zone UTM ?', 'Ajoutez 180 à la longitude, divisez par 6, gardez la partie entière et ajoutez 1.'), ('La conversion WGS 84 vers UTM est-elle exacte ?', 'Le calcul oui : même datum, donc moins d’un millimètre d’erreur ajoutée. Sur le terrain, le résultat n’est jamais plus précis que vos coordonnées d’origine.')]),
 'de': dict(title='WGS 84 (Breite/Länge) online in UTM umrechnen, kostenlos', crumb='WGS 84 in UTM',
   desc='Rechnen Sie WGS-84-Breite/Länge kostenlos online in UTM-Koordinaten um: Rechenbeispiel für Riad in Zone 38N, so finden Sie die Zonennummer, und Stapelumrechnung aus Excel.',
   h1='WGS-84-Breite/Länge in UTM umrechnen', eyebrow='Koordinatenumrechnung · kostenlos', lead='Die UTM-Zone bestimmen, ein mit PROJ geprüftes Rechenbeispiel und alle Punkte auf einmal umrechnen.',
   intro='GPS, Smartphones und Google Earth liefern Breite und Länge auf WGS 84. Zum Zeichnen im CAD oder zum Messen von Strecken und Flächen in Metern brauchen Sie <b>UTM</b>. Zonennummer = ganzzahliger Teil von ((Länge + 180) ÷ 6) + 1; Riad auf 46,7° O liegt in Zone 38.',
   h_ex='Rechenbeispiel: Riad',
   acc='WGS 84 in UTM ist eine reine Projektion auf demselben Datum, die Rechnung fügt weniger als einen Millimeter Fehler hinzu. Die tatsächliche Genauigkeit hängt von Ihren Ausgangskoordinaten ab. Dieses Beispiel stimmt mit der PROJ-Bibliothek überein.',
   sys=(('WGS 84 geografisch (Breite/Länge)', 'EPSG:4326'), ('WGS 84 / UTM Zone 38N (Zentral-Saudi-Arabien)', 'EPSG:32638')),
   ex=(('Breite', '24.7136°'), ('Länge', '46.6753°'), ('Rechtswert (UTM 38N)', '669459.622 m'), ('Hochwert (UTM 38N)', '2734271.672 m')),
   faq=[('Wie finde ich meine UTM-Zone?', 'Länge plus 180, geteilt durch 6, Nachkommastellen weglassen und 1 addieren.'), ('Ist die Umrechnung WGS 84 in UTM exakt?', 'Die Rechnung ja: gleiches Datum, also unter einem Millimeter zusätzlicher Fehler. Im Gelände ist das Ergebnis nur so genau wie Ihre Ausgangskoordinaten.')]),
 'es': dict(title='Convertir WGS 84 (latitud/longitud) a UTM en línea, gratis', crumb='WGS 84 a UTM',
   desc='Convierta latitud/longitud WGS 84 a coordenadas UTM en línea y gratis: ejemplo resuelto para Riad en la zona 38N, cómo saber el número de zona y conversión por lotes desde Excel.',
   h1='Convertir latitud/longitud WGS 84 a UTM', eyebrow='Conversión de coordenadas · gratis', lead='Cómo saber la zona UTM, un ejemplo resuelto comprobado con PROJ y la conversión de todos sus puntos a la vez.',
   intro='El GPS, los móviles y Google Earth dan latitud y longitud en WGS 84. Para dibujar en CAD o medir distancias y superficies en metros necesita <b>UTM</b>. Número de zona = parte entera de ((longitud + 180) ÷ 6) + 1; Riad, a 46,7° E, está en la zona 38.',
   h_ex='Ejemplo resuelto: Riad',
   acc='WGS 84 a UTM es una proyección pura sobre el mismo datum, así que el cálculo añade menos de un milímetro de error. La precisión real depende de sus coordenadas de origen. Este ejemplo coincide con la biblioteca PROJ.',
   sys=(('WGS 84 geográficas (lat/lon)', 'EPSG:4326'), ('WGS 84 / UTM zona 38N (centro de Arabia Saudí)', 'EPSG:32638')),
   ex=(('Latitud', '24.7136°'), ('Longitud', '46.6753°'), ('Este (UTM 38N)', '669459.622 m'), ('Norte (UTM 38N)', '2734271.672 m')),
   faq=[('¿Cómo sé mi zona UTM?', 'Sume 180 a la longitud, divida entre 6, quite los decimales y sume 1.'), ('¿Es exacta la conversión de WGS 84 a UTM?', 'El cálculo sí: mismo datum, así que añade menos de un milímetro. En el terreno, el resultado es tan preciso como sus coordenadas de origen.')]),
},
'convert-ain-el-abd-to-ksa-grf17': {
 'fr': dict(title='Convertir Ain el Abd en KSA-GRF17 (référentiel saoudien) en ligne', crumb='Ain el Abd vers KSA-GRF17',
   desc='Convertissez des coordonnées UTM Ain el Abd 1970 vers le référentiel saoudien KSA-GRF17 en ligne et gratuitement, avec un exemple calculé, la transformation utilisée et sa précision.',
   h1='Convertir Ain el Abd en KSA-GRF17', eyebrow='Arabie saoudite · changement de datum', lead='Ce qui change entre les deux systèmes, un exemple calculé vérifié avec PROJ, et la précision à attendre.',
   intro='Beaucoup d’anciens plans et levés saoudiens sont sur le datum <b>Ain el Abd 1970</b>, alors que les nouveaux travaux utilisent <b>KSA-GRF17</b>. Passer de l’un à l’autre est un changement de datum, pas seulement une projection : les points bougent de plusieurs dizaines de mètres et les paramètres utilisés comptent.',
   h_ex='Exemple calculé',
   acc='Transformation utilisée : Ain el Abd vers WGS 84 (EPSG:1111, le même WKID dans ArcGIS Pro et QGIS), précision d’environ ±18 m. Suffisant pour la cartographie et le SIG ; pour un levé précis, saisissez les paramètres locaux officiels dans les réglages avancés de l’outil.',
   sys=(('Ain el Abd / UTM zone 38N', 'EPSG:20438'), ('KSA-GRF17 / UTM zone 38N', 'EPSG:9358')),
   ex=(('Est Ain el Abd', '670000.000 m'), ('Nord Ain el Abd', '2735000.000 m'), ('Est KSA-GRF17', '669934.630 m'), ('Nord KSA-GRF17', '2735012.707 m')),
   faq=[('Quel écart entre Ain el Abd et KSA-GRF17 ?', 'Dans cet exemple, le point se déplace d’environ 66 m en est-ouest et 13 m en nord-sud ; cela varie selon le lieu.'), ('Quelle est la précision de la conversion ?', 'La transformation générale est d’environ ±18 m ; utilisez des paramètres locaux officiels pour un levé précis.')]),
 'de': dict(title='Ain el Abd online in KSA-GRF17 (saudischer Bezugsrahmen) umrechnen', crumb='Ain el Abd in KSA-GRF17',
   desc='Rechnen Sie UTM-Koordinaten in Ain el Abd 1970 kostenlos online in den saudischen Bezugsrahmen KSA-GRF17 um, mit Rechenbeispiel, verwendeter Transformation und Genauigkeit.',
   h1='Ain el Abd in KSA-GRF17 umrechnen', eyebrow='Saudi-Arabien · Datumstransformation', lead='Was sich zwischen den beiden Systemen ändert, ein mit PROJ geprüftes Beispiel und die zu erwartende Genauigkeit.',
   intro='Viele ältere saudische Pläne und Vermessungen liegen im Datum <b>Ain el Abd 1970</b>, neue Arbeiten verwenden <b>KSA-GRF17</b>. Der Wechsel ist eine Datumstransformation, nicht nur eine Projektion: Punkte verschieben sich um mehrere Dutzend Meter, und die verwendeten Parameter sind entscheidend.',
   h_ex='Rechenbeispiel',
   acc='Verwendete Transformation: Ain el Abd nach WGS 84 (EPSG:1111, dieselbe WKID in ArcGIS Pro und QGIS), Genauigkeit etwa ±18 m. Ausreichend für Kartierung und GIS; für genaue Vermessung tragen Sie die amtlichen lokalen Parameter in den erweiterten Einstellungen des Werkzeugs ein.',
   sys=(('Ain el Abd / UTM Zone 38N', 'EPSG:20438'), ('KSA-GRF17 / UTM Zone 38N', 'EPSG:9358')),
   ex=(('Rechtswert Ain el Abd', '670000.000 m'), ('Hochwert Ain el Abd', '2735000.000 m'), ('Rechtswert KSA-GRF17', '669934.630 m'), ('Hochwert KSA-GRF17', '2735012.707 m')),
   faq=[('Wie weit liegen Ain el Abd und KSA-GRF17 auseinander?', 'In diesem Beispiel verschiebt sich der Punkt um etwa 66 m in Ost-West- und 13 m in Nord-Süd-Richtung; das hängt vom Ort ab.'), ('Wie genau ist die Umrechnung?', 'Die allgemeine Transformation liegt bei etwa ±18 m; für genaue Vermessung amtliche lokale Parameter verwenden.')]),
 'es': dict(title='Convertir Ain el Abd a KSA-GRF17 (marco geodésico saudí) en línea', crumb='Ain el Abd a KSA-GRF17',
   desc='Convierta coordenadas UTM de Ain el Abd 1970 al marco saudí KSA-GRF17 en línea y gratis, con un ejemplo resuelto, la transformación usada y su precisión.',
   h1='Convertir Ain el Abd a KSA-GRF17', eyebrow='Arabia Saudí · transformación de datum', lead='Qué cambia entre los dos sistemas, un ejemplo resuelto comprobado con PROJ y la precisión que puede esperar.',
   intro='Muchos planos y levantamientos saudíes antiguos están en el datum <b>Ain el Abd 1970</b>, mientras que los trabajos nuevos usan <b>KSA-GRF17</b>. Pasar de uno a otro es una transformación de datum, no solo una proyección: los puntos se mueven decenas de metros y los parámetros que use importan.',
   h_ex='Ejemplo resuelto',
   acc='Transformación usada: Ain el Abd a WGS 84 (EPSG:1111, el mismo WKID en ArcGIS Pro y QGIS), precisión de unos ±18 m. Suficiente para cartografía y SIG; para topografía de precisión introduzca los parámetros locales oficiales en los ajustes avanzados de la herramienta.',
   sys=(('Ain el Abd / UTM zona 38N', 'EPSG:20438'), ('KSA-GRF17 / UTM zona 38N', 'EPSG:9358')),
   ex=(('Este Ain el Abd', '670000.000 m'), ('Norte Ain el Abd', '2735000.000 m'), ('Este KSA-GRF17', '669934.630 m'), ('Norte KSA-GRF17', '2735012.707 m')),
   faq=[('¿Cuánta diferencia hay entre Ain el Abd y KSA-GRF17?', 'En este ejemplo el punto se mueve unos 66 m este-oeste y 13 m norte-sur; varía según el lugar.'), ('¿Qué precisión tiene la conversión?', 'La transformación general es de unos ±18 m; use parámetros locales oficiales para levantamientos de precisión.')]),
},
'convert-egypt-red-belt-wgs84': {
 'fr': dict(title='Convertir la ceinture rouge d’Égypte (Egypt 1907) en WGS 84 en ligne', crumb='Ceinture rouge vers WGS 84',
   desc='Convertissez des coordonnées Egypt 1907 ceinture rouge en latitude/longitude WGS 84 en ligne et gratuitement, avec un exemple au Caire, la précision et les ceintures violette et bleue.',
   h1='Convertir la ceinture rouge d’Égypte (Egypt 1907) en WGS 84', eyebrow='Égypte · ceintures', lead='Un exemple au Caire vérifié avec PROJ, la précision, et la conversion d’un fichier entier.',
   intro='Les cartes topographiques en Égypte utilisent le datum <b>Egypt 1907</b> avec des ceintures : rouge (centre, Le Caire et le Delta), violette (ouest) et bleue (est et Sinaï). Pour voir vos points dans Google Earth ou les utiliser avec un GPS, convertissez-les en <b>WGS 84</b>.',
   h_ex='Exemple calculé : Le Caire',
   acc='Transformation utilisée : Egypt 1907 vers WGS 84 (EPSG:7697, le même WKID dans ArcGIS Pro et QGIS), précision d’environ ±1,2 m.',
   sys=(('Egypt 1907 / Red Belt', 'EPSG:22992'), ('WGS 84 géographique', 'EPSG:4326')),
   ex=(('Est ceinture rouge', '637572.014 m'), ('Nord ceinture rouge', '814928.889 m'), ('Latitude WGS 84', '30.04441999°'), ('Longitude WGS 84', '31.23571200°')),
   faq=[('Dans quelle ceinture suis-je ?', 'Rouge pour Le Caire, le Delta et le centre, violette pour l’ouest, bleue pour l’est et le Sinaï.'), ('Quelle précision ?', 'Environ ±1,2 m avec EPSG:7697.')]),
 'de': dict(title='Ägypten Red Belt (Egypt 1907) online in WGS 84 umrechnen', crumb='Red Belt in WGS 84',
   desc='Rechnen Sie Koordinaten in Egypt 1907 Red Belt kostenlos online in WGS-84-Breite/Länge um, mit Beispiel in Kairo, der Genauigkeit und den Purple- und Blue-Belts.',
   h1='Ägypten Red Belt (Egypt 1907) in WGS 84 umrechnen', eyebrow='Ägypten · Gitterstreifen', lead='Ein mit PROJ geprüftes Beispiel in Kairo, die Genauigkeit und die Umrechnung einer ganzen Datei.',
   intro='Vermessungskarten in Ägypten verwenden das Datum <b>Egypt 1907</b> mit Gitterstreifen: Red (Mitte, Kairo und Delta), Purple (Westen) und Blue (Osten und Sinai). Um Punkte in Google Earth zu sehen oder mit GPS zu nutzen, rechnen Sie sie in <b>WGS 84</b> um.',
   h_ex='Rechenbeispiel: Kairo',
   acc='Verwendete Transformation: Egypt 1907 nach WGS 84 (EPSG:7697, dieselbe WKID in ArcGIS Pro und QGIS), Genauigkeit etwa ±1,2 m.',
   sys=(('Egypt 1907 / Red Belt', 'EPSG:22992'), ('WGS 84 geografisch', 'EPSG:4326')),
   ex=(('Rechtswert Red Belt', '637572.014 m'), ('Hochwert Red Belt', '814928.889 m'), ('Breite WGS 84', '30.04441999°'), ('Länge WGS 84', '31.23571200°')),
   faq=[('In welchem Streifen liege ich?', 'Red für Kairo, das Delta und Mittelägypten, Purple für den Westen, Blue für den Osten und den Sinai.'), ('Wie genau ist das?', 'Etwa ±1,2 m mit EPSG:7697.')]),
 'es': dict(title='Convertir el cinturón rojo de Egipto (Egypt 1907) a WGS 84 en línea', crumb='Cinturón rojo a WGS 84',
   desc='Convierta coordenadas Egypt 1907 cinturón rojo a latitud/longitud WGS 84 en línea y gratis, con un ejemplo en El Cairo, la precisión y los cinturones púrpura y azul.',
   h1='Convertir el cinturón rojo de Egipto (Egypt 1907) a WGS 84', eyebrow='Egipto · cinturones', lead='Un ejemplo en El Cairo comprobado con PROJ, la precisión y la conversión de un archivo completo.',
   intro='Los mapas topográficos de Egipto usan el datum <b>Egypt 1907</b> con cinturones: rojo (centro, El Cairo y el Delta), púrpura (oeste) y azul (este y Sinaí). Para ver los puntos en Google Earth o usarlos con GPS hay que convertirlos a <b>WGS 84</b>.',
   h_ex='Ejemplo resuelto: El Cairo',
   acc='Transformación usada: Egypt 1907 a WGS 84 (EPSG:7697, el mismo WKID en ArcGIS Pro y QGIS), precisión de unos ±1,2 m.',
   sys=(('Egypt 1907 / Red Belt', 'EPSG:22992'), ('WGS 84 geográficas', 'EPSG:4326')),
   ex=(('Este cinturón rojo', '637572.014 m'), ('Norte cinturón rojo', '814928.889 m'), ('Latitud WGS 84', '30.04441999°'), ('Longitud WGS 84', '31.23571200°')),
   faq=[('¿En qué cinturón estoy?', 'Rojo para El Cairo, el Delta y el centro, púrpura para el oeste, azul para el este y el Sinaí.'), ('¿Qué precisión tiene?', 'Unos ±1,2 m con EPSG:7697.')]),
},
'convert-dltm-to-wgs84': {
 'fr': dict(title='Convertir des coordonnées DLTM de Dubaï en WGS 84 en ligne', crumb='DLTM vers WGS 84',
   desc='Convertissez des coordonnées Dubai Local Transverse Mercator (DLTM) en latitude/longitude WGS 84 en ligne et gratuitement, avec un exemple vérifié avec PROJ et la conversion en lot depuis Excel.',
   h1='Convertir DLTM (Dubaï) en WGS 84', eyebrow='Émirats · Dubaï', lead='Un exemple calculé vérifié avec PROJ, et la conversion de tous vos points en une fois.',
   intro='La municipalité de Dubaï utilise la projection <b>Dubai Local TM (DLTM)</b> sur le datum WGS 84. La conversion en latitude/longitude est donc une simple projection, sans changement de datum, et très précise.',
   h_ex='Exemple calculé',
   acc='Même datum (WGS 84) : c’est une simple projection qui ajoute moins d’un millimètre d’erreur de calcul ; la précision réelle dépend de vos coordonnées d’origine.',
   sys=(('WGS 84 / Dubai Local TM', 'EPSG:3997'), ('WGS 84 géographique', 'EPSG:4326')),
   ex=(('Est DLTM', '495000.000 m'), ('Nord DLTM', '2785000.000 m'), ('Latitude', '25.17102283°'), ('Longitude', '55.28373504°')),
   faq=[('DLTM est-il la même chose que l’UTM ?', 'Non. DLTM est un Mercator transverse local pour Dubaï, avec des paramètres différents de l’UTM zone 40N, mais les deux sont sur WGS 84.')]),
 'de': dict(title='Dubai-DLTM-Koordinaten online in WGS 84 umrechnen', crumb='DLTM in WGS 84',
   desc='Rechnen Sie Koordinaten in Dubai Local Transverse Mercator (DLTM) kostenlos online in WGS-84-Breite/Länge um, mit einem mit PROJ geprüften Beispiel und Stapelumrechnung aus Excel.',
   h1='Dubai DLTM in WGS 84 umrechnen', eyebrow='VAE · Dubai', lead='Ein mit PROJ geprüftes Rechenbeispiel und alle Punkte auf einmal umrechnen.',
   intro='Die Stadtverwaltung Dubai verwendet die Projektion <b>Dubai Local TM (DLTM)</b> auf dem Datum WGS 84. Die Umrechnung in Breite/Länge ist deshalb eine reine Projektion ohne Datumswechsel und sehr genau.',
   h_ex='Rechenbeispiel',
   acc='Gleiches Datum (WGS 84), also eine reine Projektion mit weniger als einem Millimeter Rechenfehler; die tatsächliche Genauigkeit hängt von Ihren Ausgangskoordinaten ab.',
   sys=(('WGS 84 / Dubai Local TM', 'EPSG:3997'), ('WGS 84 geografisch', 'EPSG:4326')),
   ex=(('Rechtswert DLTM', '495000.000 m'), ('Hochwert DLTM', '2785000.000 m'), ('Breite', '25.17102283°'), ('Länge', '55.28373504°')),
   faq=[('Ist DLTM dasselbe wie UTM?', 'Nein. DLTM ist eine lokale transversale Mercatorprojektion für Dubai mit anderen Parametern als UTM Zone 40N, beide liegen aber auf WGS 84.')]),
 'es': dict(title='Convertir coordenadas DLTM de Dubái a WGS 84 en línea', crumb='DLTM a WGS 84',
   desc='Convierta coordenadas Dubai Local Transverse Mercator (DLTM) a latitud/longitud WGS 84 en línea y gratis, con un ejemplo comprobado con PROJ y conversión por lotes desde Excel.',
   h1='Convertir DLTM de Dubái a WGS 84', eyebrow='EAU · Dubái', lead='Un ejemplo resuelto comprobado con PROJ y la conversión de todos sus puntos a la vez.',
   intro='El Ayuntamiento de Dubái usa la proyección <b>Dubai Local TM (DLTM)</b> sobre el datum WGS 84. Pasar a latitud/longitud es solo una proyección, sin cambio de datum, así que es muy preciso.',
   h_ex='Ejemplo resuelto',
   acc='Mismo datum (WGS 84): es una proyección pura que añade menos de un milímetro de error de cálculo; la precisión real depende de sus coordenadas de origen.',
   sys=(('WGS 84 / Dubai Local TM', 'EPSG:3997'), ('WGS 84 geográficas', 'EPSG:4326')),
   ex=(('Este DLTM', '495000.000 m'), ('Norte DLTM', '2785000.000 m'), ('Latitud', '25.17102283°'), ('Longitud', '55.28373504°')),
   faq=[('¿DLTM es lo mismo que UTM?', 'No. DLTM es una Mercator transversa local para Dubái con parámetros distintos de la UTM zona 40N, aunque ambas están en WGS 84.')]),
},
'convert-qnd95-to-wgs84': {
 'fr': dict(title='Convertir WGS 84 en QND95 (grille nationale du Qatar) en ligne', crumb='WGS 84 vers QND95 Qatar',
   desc='Convertissez la latitude/longitude WGS 84 en coordonnées QND95 Qatar National Grid et inversement, en ligne et gratuitement, avec un exemple à Doha vérifié avec PROJ.',
   h1='Convertir WGS 84 en QND95 (Qatar) et inversement', eyebrow='Qatar · changement de datum', lead='Un exemple à Doha vérifié avec PROJ, la transformation utilisée, et la conversion d’un fichier entier.',
   intro='Les cartes et levés au Qatar utilisent <b>QND95 / Qatar National Grid</b>, un datum différent de WGS 84 : la conversion est une transformation de datum à sept paramètres, pas seulement une projection.',
   h_ex='Exemple calculé : Doha',
   acc='Transformation utilisée : QND95 vers WGS 84 (EPSG:1840, le même WKID dans ArcGIS Pro et QGIS) pour le Qatar terrestre. Cet exemple correspond à la bibliothèque PROJ au millimètre.',
   sys=(('WGS 84 géographique', 'EPSG:4326'), ('QND95 / Qatar National Grid', 'EPSG:2932')),
   ex=(('Latitude', '25.2854°'), ('Longitude', '51.5310°'), ('Est QND95', '231735.610 m'), ('Nord QND95', '392498.417 m')),
   faq=[('Quel est le code EPSG de la grille nationale du Qatar ?', 'QND95 / Qatar National Grid est EPSG:2932.'), ('Peut-on reconvertir QND95 en WGS 84 ?', 'Oui, inversez les deux systèmes dans l’outil.')]),
 'de': dict(title='WGS 84 online in QND95 (Qatar National Grid) umrechnen', crumb='WGS 84 in QND95 Katar',
   desc='Rechnen Sie WGS-84-Breite/Länge kostenlos online in QND95-Koordinaten (Qatar National Grid) um und zurück, mit einem mit PROJ geprüften Beispiel in Doha.',
   h1='WGS 84 in QND95 (Katar) umrechnen und zurück', eyebrow='Katar · Datumstransformation', lead='Ein mit PROJ geprüftes Beispiel in Doha, die verwendete Transformation und die Umrechnung einer ganzen Datei.',
   intro='Karten und Vermessungen in Katar verwenden <b>QND95 / Qatar National Grid</b>, ein anderes Datum als WGS 84. Die Umrechnung ist deshalb eine Datumstransformation mit sieben Parametern, nicht nur eine Projektion.',
   h_ex='Rechenbeispiel: Doha',
   acc='Verwendete Transformation: QND95 nach WGS 84 (EPSG:1840, dieselbe WKID in ArcGIS Pro und QGIS) für das Festland von Katar. Dieses Beispiel stimmt millimetergenau mit der PROJ-Bibliothek überein.',
   sys=(('WGS 84 geografisch', 'EPSG:4326'), ('QND95 / Qatar National Grid', 'EPSG:2932')),
   ex=(('Breite', '25.2854°'), ('Länge', '51.5310°'), ('Rechtswert QND95', '231735.610 m'), ('Hochwert QND95', '392498.417 m')),
   faq=[('Welchen EPSG-Code hat das Qatar National Grid?', 'QND95 / Qatar National Grid ist EPSG:2932.'), ('Kann ich QND95 zurück in WGS 84 umrechnen?', 'Ja, tauschen Sie im Werkzeug die beiden Systeme.')]),
 'es': dict(title='Convertir WGS 84 a QND95 (cuadrícula nacional de Catar) en línea', crumb='WGS 84 a QND95 Catar',
   desc='Convierta latitud/longitud WGS 84 a coordenadas QND95 Qatar National Grid y al revés, en línea y gratis, con un ejemplo en Doha comprobado con PROJ.',
   h1='Convertir WGS 84 a QND95 (Catar) y al revés', eyebrow='Catar · transformación de datum', lead='Un ejemplo en Doha comprobado con PROJ, la transformación usada y la conversión de un archivo completo.',
   intro='Los mapas y levantamientos de Catar usan <b>QND95 / Qatar National Grid</b>, un datum distinto de WGS 84, así que la conversión es una transformación de datum de siete parámetros, no solo una proyección.',
   h_ex='Ejemplo resuelto: Doha',
   acc='Transformación usada: QND95 a WGS 84 (EPSG:1840, el mismo WKID en ArcGIS Pro y QGIS) para Catar continental. Este ejemplo coincide con la biblioteca PROJ al milímetro.',
   sys=(('WGS 84 geográficas', 'EPSG:4326'), ('QND95 / Qatar National Grid', 'EPSG:2932')),
   ex=(('Latitud', '25.2854°'), ('Longitud', '51.5310°'), ('Este QND95', '231735.610 m'), ('Norte QND95', '392498.417 m')),
   faq=[('¿Cuál es el código EPSG de la cuadrícula nacional de Catar?', 'QND95 / Qatar National Grid es EPSG:2932.'), ('¿Puedo convertir QND95 de vuelta a WGS 84?', 'Sí, intercambie los dos sistemas en la herramienta.')]),
},
'state-plane-converter': {
 'fr': dict(title='Convertisseur State Plane (NAD83, pieds US ou mètres) en ligne', crumb='Convertisseur State Plane (NAD83)',
   desc='Convertissez la latitude/longitude WGS 84 en coordonnées State Plane américaines sur NAD83, en mètres ou en pieds, pour chaque État, avec un exemple à Austin (Texas) vérifié avec PROJ.',
   h1='Convertir WGS 84 en State Plane américain (NAD83)', eyebrow='États-Unis · State Plane', lead='Choisissez la zone de l’État, en mètres ou en pieds, avec un exemple calculé vérifié avec PROJ.',
   intro='Les levés américains et les données SIG des comtés utilisent le <b>State Plane Coordinate System of 1983 (SPCS83)</b> sur <b>NAD83</b>. Chaque État a une ou plusieurs zones, et beaucoup de données existantes sont en pieds d’arpentage US. GeoConvert propose 122 zones en mètres et 102 en pieds, plus NAD83 géographique et NAD83 / UTM.',
   h_ex='Exemple calculé : Austin (Texas)',
   acc='Transformation utilisée : NAD83 vers WGS 84 (EPSG:1188 ; EPSG:1252 à Hawaï), précision d’environ ±4 m. Cet exemple correspond à la bibliothèque PROJ au millimètre. Le NIST a retiré le pied d’arpentage US après le 31 décembre 2022 au profit du pied international ; l’outil indique pour chaque zone l’unité que définit l’EPSG (ftUS ou ft).',
   sys=(('WGS 84 géographique', 'EPSG:4326'), ('NAD83 / Texas Central (ftUS)', 'EPSG:2277'), ('NAD83 / Texas Central (mètres)', 'EPSG:32139')),
   ex=(('Latitude', '30.2672°'), ('Longitude', '-97.7431°'), ('Est (ftUS)', '3114226.214'), ('Nord (ftUS)', '10070436.131'), ('Est (m)', '949218.049'), ('Nord (m)', '3069475.072')),
   faq=[('Comment trouver ma zone State Plane ?', 'Avec l’État et le comté : la plupart des États sont divisés en Nord / Centre / Sud ou Est / Ouest. Choisissez la zone dans l’outil et vérifiez le point sur la carte ; s’il tombe loin, la zone est fausse.'), ('Pieds US ou pieds internationaux ?', 'Ils diffèrent d’environ 2 millionièmes. La plupart des données anciennes des États sont en pieds US ; l’outil utilise l’unité de chaque zone telle que l’EPSG la définit.')]),
 'de': dict(title='State-Plane-Umrechner (NAD83, US-Fuß oder Meter) online', crumb='State-Plane-Umrechner (NAD83)',
   desc='Rechnen Sie WGS-84-Breite/Länge in US-State-Plane-Koordinaten auf NAD83 um, in Metern oder Fuß, für jeden Bundesstaat, mit einem mit PROJ geprüften Beispiel in Austin, Texas.',
   h1='WGS 84 in US State Plane (NAD83) umrechnen', eyebrow='USA · State Plane', lead='Zone des Bundesstaats wählen, Meter oder Fuß, mit einem mit PROJ geprüften Rechenbeispiel.',
   intro='US-Vermessungen und GIS-Daten der Countys verwenden das <b>State Plane Coordinate System of 1983 (SPCS83)</b> auf <b>NAD83</b>. Jeder Bundesstaat hat eine oder mehrere Zonen, und viele vorhandene Daten sind in US-Survey-Fuß. GeoConvert bietet 122 Zonen in Metern und 102 in Fuß, dazu NAD83 geografisch und NAD83 / UTM.',
   h_ex='Rechenbeispiel: Austin, Texas',
   acc='Verwendete Transformation: NAD83 nach WGS 84 (EPSG:1188; EPSG:1252 auf Hawaii), Genauigkeit etwa ±4 m. Dieses Beispiel stimmt millimetergenau mit der PROJ-Bibliothek überein. Das NIST hat den US-Survey-Fuß nach dem 31. Dezember 2022 zugunsten des internationalen Fußes abgeschafft; das Werkzeug kennzeichnet jede Zone mit der Einheit, die EPSG für sie festlegt (ftUS oder ft).',
   sys=(('WGS 84 geografisch', 'EPSG:4326'), ('NAD83 / Texas Central (ftUS)', 'EPSG:2277'), ('NAD83 / Texas Central (Meter)', 'EPSG:32139')),
   ex=(('Breite', '30.2672°'), ('Länge', '-97.7431°'), ('Rechtswert (ftUS)', '3114226.214'), ('Hochwert (ftUS)', '10070436.131'), ('Rechtswert (m)', '949218.049'), ('Hochwert (m)', '3069475.072')),
   faq=[('Wie finde ich meine State-Plane-Zone?', 'Über Bundesstaat und County: Die meisten Staaten sind in Nord / Mitte / Süd oder Ost / West geteilt. Wählen Sie die Zone im Werkzeug und prüfen Sie den Punkt auf der Karte; liegt er weit daneben, ist die Zone falsch.'), ('US-Survey-Fuß oder internationaler Fuß?', 'Sie unterscheiden sich um etwa 2 Millionstel. Die meisten älteren Daten der Staaten sind in US-Survey-Fuß; das Werkzeug verwendet die Einheit jeder Zone so, wie EPSG sie festlegt.')]),
 'es': dict(title='Conversor State Plane (NAD83, pies US o metros) en línea', crumb='Conversor State Plane (NAD83)',
   desc='Convierta latitud/longitud WGS 84 a coordenadas State Plane de EE. UU. en NAD83, en metros o pies, para cada estado, con un ejemplo en Austin (Texas) comprobado con PROJ.',
   h1='Convertir WGS 84 a State Plane de EE. UU. (NAD83)', eyebrow='EE. UU. · State Plane', lead='Elija la zona del estado, en metros o pies, con un ejemplo resuelto comprobado con PROJ.',
   intro='Los levantamientos en EE. UU. y los datos SIG de los condados usan el <b>State Plane Coordinate System of 1983 (SPCS83)</b> en <b>NAD83</b>. Cada estado tiene una o más zonas, y muchos datos existentes están en pies topográficos de EE. UU. GeoConvert ofrece 122 zonas en metros y 102 en pies, además de NAD83 geográficas y NAD83 / UTM.',
   h_ex='Ejemplo resuelto: Austin (Texas)',
   acc='Transformación usada: NAD83 a WGS 84 (EPSG:1188; EPSG:1252 en Hawái), precisión de unos ±4 m. Este ejemplo coincide con la biblioteca PROJ al milímetro. El NIST retiró el pie topográfico de EE. UU. después del 31 de diciembre de 2022 en favor del pie internacional; la herramienta marca cada zona con la unidad que define EPSG (ftUS o ft).',
   sys=(('WGS 84 geográficas', 'EPSG:4326'), ('NAD83 / Texas Central (ftUS)', 'EPSG:2277'), ('NAD83 / Texas Central (metros)', 'EPSG:32139')),
   ex=(('Latitud', '30.2672°'), ('Longitud', '-97.7431°'), ('Este (ftUS)', '3114226.214'), ('Norte (ftUS)', '10070436.131'), ('Este (m)', '949218.049'), ('Norte (m)', '3069475.072')),
   faq=[('¿Cómo sé mi zona State Plane?', 'Por el estado y el condado: la mayoría de los estados se dividen en Norte / Centro / Sur o Este / Oeste. Elija la zona en la herramienta y compruebe el punto en el mapa; si cae lejos, la zona es incorrecta.'), ('¿Pies de EE. UU. o pies internacionales?', 'Difieren en unas 2 partes por millón. La mayoría de los datos antiguos de los estados están en pies de EE. UU.; la herramienta usa la unidad de cada zona tal como la define EPSG.')]),
},
}

PAGES = {}
for d in C.D:
    for l in L3:
        t = dict(TX[d['slug']][l])
        c = COMMON[l]
        t.update(h_sys=c['h_sys'], th=c['th'], h_how=c['h_how'], how=HOW[l], **{'try': c['try_']})
        d[l] = t
    PAGES[d['slug']] = {l: C.conv(l, d) for l in L3}

# ---------------- Land area calculator ----------------
UN = {  # unit id: (fr, de, es)
 'm2': ('Mètre carré (m²)', 'Quadratmeter (m²)', 'Metro cuadrado (m²)'),
 'feddan': ('Feddan (Égypte)', 'Feddan (Ägypten)', 'Feddan (Egipto)'),
 'qirat': ('Qirat (1/24 de feddan)', 'Qirat (1/24 Feddan)', 'Qirat (1/24 de feddan)'),
 'sahm': ('Sahm (1/24 de qirat)', 'Sahm (1/24 Qirat)', 'Sahm (1/24 de qirat)'),
 'dunam': ('Dunam / dönüm (métrique)', 'Dunam / Dönüm (metrisch)', 'Dunam / dönüm (métrico)'),
 'dunam-iq': ('Dunam irakien', 'Irakisches Dunam', 'Dunam iraquí'),
 'ha': ('Hectare', 'Hektar', 'Hectárea'),
 'acre': ('Acre', 'Acre', 'Acre'),
 'km2': ('Kilomètre carré', 'Quadratkilometer', 'Kilómetro cuadrado'),
 'ft2': ('Pied carré', 'Quadratfuß', 'Pie cuadrado'),
 'yd2': ('Yard carré', 'Quadratyard', 'Yarda cuadrada'),
}
n0 = len(C.UNITS[0])
C.UNITS[:] = [u[:n0] + UN[u[0]] for u in C.UNITS]
C.LI.update({'fr': n0, 'de': n0 + 1, 'es': n0 + 2})

W = {
 'fr': ('Surface', 'Unité', 'Unité', 'Valeur', 'Ou calculez la surface d’une parcelle à partir de ses coordonnées', 'Saisissez les coordonnées des sommets dans l’ordre (Est Nord), un point par ligne, en mètres (UTM ou grille locale) :', 'Calculer la surface'),
 'de': ('Fläche', 'Einheit', 'Einheit', 'Wert', 'Oder die Fläche eines Grundstücks aus seinen Eckkoordinaten berechnen', 'Eckkoordinaten der Reihe nach eingeben (Rechtswert Hochwert), ein Punkt pro Zeile, in Metern (UTM oder lokales Gitter):', 'Fläche berechnen'),
 'es': ('Superficie', 'Unidad', 'Unidad', 'Valor', 'O calcule la superficie de una parcela a partir de sus coordenadas', 'Escriba las coordenadas de los vértices en orden (Este Norte), un punto por línea, en metros (UTM o cuadrícula local):', 'Calcular superficie'),
}
_orig_area_calc = C.area_calc
def area_calc(lang):
    if lang not in W:
        return _orig_area_calc(lang)
    i = C.LI[lang]; w = W[lang]
    opts = ''.join(f'<option value="{u[0]}"' + (' selected' if u[0] == 'ha' else '') + f'>{u[i]}</option>' for u in C.UNITS)
    rows = ''.join(f'<tr data-u="{u[0]}" data-m2="{u[1]!r}"><td>{u[i]}</td><td><output></output></td></tr>' for u in C.UNITS)
    return (f'<div class="lc" id="area"><div class="lc-in"><label>{w[0]}<input id="area-v" type="text" inputmode="decimal" value="1"></label>'
            f'<label>{w[1]}<select id="area-u">{opts}</select></label></div>'
            f'<table class="lc-table"><tr><th>{w[2]}</th><th>{w[3]}</th></tr>{rows}</table>'
            f'<h2 class="lp-h3">{w[4]}</h2><label>{w[5]}<textarea id="area-xy">669400 2734200\n669500 2734200\n669500 2734300\n669400 2734300</textarea></label>'
            f'<button type="button" class="button button-dark" id="area-calc">{w[6]}</button> <output id="area-xy-out" class="lq-score"></output></div>')

AREA = {
'fr': dict(title='Convertisseur de surfaces : hectare, m², acre, dunam et feddan', crumb='Calcul de surface de terrain',
  desc='Calculateur de surface de terrain gratuit : convertissez instantanément entre hectare, mètre carré, acre, dunam, feddan et pied carré, et obtenez la surface d’une parcelle à partir de ses coordonnées.',
  h1='Calcul de surface de terrain : hectare, m², acre et dunam', eyebrow='Conversion de surfaces · gratuit', lead='Saisissez une surface dans n’importe quelle unité pour la voir dans toutes les autres, ou calculez la surface d’une parcelle à partir de ses coordonnées.',
  after='''<h2>Facteurs de conversion</h2><table><tr><th>Unité</th><th>En mètres carrés</th></tr><tr><td>1 hectare</td><td>10 000 m² (= 100 ares)</td></tr><tr><td>1 kilomètre carré</td><td>1 000 000 m² = 100 hectares</td></tr><tr><td>1 acre</td><td>4 046,8564224 m² (exact)</td></tr><tr><td>1 pied carré</td><td>0,09290304 m² (exact)</td></tr>
<tr><td>1 dunam métrique / dönüm</td><td>1 000 m²</td></tr><tr><td>1 dunam irakien</td><td>2 500 m²</td></tr><tr><td>1 feddan (Égypte)</td><td>4 200,833 m² = 24 qirat</td></tr></table>
<h2>Surface à partir des coordonnées</h2><p>Le calculateur utilise la méthode des coordonnées (formule du lacet) : surface = moitié de la valeur absolue de Σ(x₁y₂ − x₂y₁) sur le contour. Les coordonnées doivent être en mètres sur une projection comme l’UTM, pas en latitude/longitude. Convertissez d’abord avec <a href="/learn/fr/convert-wgs84-to-utm">WGS 84 vers UTM</a>.</p>''',
  faq=[('Combien de mètres carrés dans un hectare ?', '10 000 m², soit 100 ares.'), ('Combien d’hectares dans un acre ?', 'Environ 0,405 hectare.'), ('Quelle est la taille d’un dunam ?', 'Un dunam métrique fait 1 000 m² ; un dunam irakien 2 500 m².')]),
'de': dict(title='Flächenrechner: Hektar, m², Acre, Dunam und Feddan umrechnen', crumb='Grundstücksfläche berechnen',
  desc='Kostenloser Flächenrechner: rechnen Sie sofort zwischen Hektar, Quadratmeter, Acre, Dunam, Feddan und Quadratfuß um und berechnen Sie die Fläche eines Grundstücks aus seinen Eckkoordinaten.',
  h1='Grundstücksfläche berechnen: Hektar, m², Acre und Dunam', eyebrow='Flächen umrechnen · kostenlos', lead='Geben Sie eine Fläche in einer beliebigen Einheit ein und sehen Sie sie in allen anderen, oder berechnen Sie eine Grundstücksfläche aus Koordinaten.',
  after='''<h2>Umrechnungsfaktoren</h2><table><tr><th>Einheit</th><th>In Quadratmetern</th></tr><tr><td>1 Hektar</td><td>10.000 m² (= 100 Ar)</td></tr><tr><td>1 Quadratkilometer</td><td>1.000.000 m² = 100 Hektar</td></tr><tr><td>1 Acre</td><td>4.046,8564224 m² (exakt)</td></tr><tr><td>1 Quadratfuß</td><td>0,09290304 m² (exakt)</td></tr>
<tr><td>1 metrisches Dunam / Dönüm</td><td>1.000 m²</td></tr><tr><td>1 irakisches Dunam</td><td>2.500 m²</td></tr><tr><td>1 Feddan (Ägypten)</td><td>4.200,833 m² = 24 Qirat</td></tr></table>
<h2>Fläche aus Koordinaten</h2><p>Der Rechner verwendet das Koordinatenverfahren (Gaußsche Trapezformel): Fläche = halber Betrag von Σ(x₁y₂ − x₂y₁) entlang des Umrings. Die Koordinaten müssen in Metern auf einer Projektion wie UTM vorliegen, nicht in Breite/Länge. Rechnen Sie vorher mit <a href="/learn/de/convert-wgs84-to-utm">WGS 84 in UTM</a> um.</p>''',
  faq=[('Wie viele Quadratmeter hat ein Hektar?', '10.000 m², also 100 Ar.'), ('Wie viele Hektar sind ein Acre?', 'Etwa 0,405 Hektar.'), ('Wie groß ist ein Dunam?', 'Ein metrisches Dunam hat 1.000 m², ein irakisches 2.500 m².')]),
'es': dict(title='Conversor de superficies: hectárea, m², acre, dunam y feddan', crumb='Calculadora de superficie',
  desc='Calculadora de superficie de terrenos gratis: convierta al instante entre hectárea, metro cuadrado, acre, dunam, feddan y pie cuadrado, y obtenga la superficie de una parcela con sus coordenadas.',
  h1='Calculadora de superficie: hectárea, m², acre y dunam', eyebrow='Conversión de superficies · gratis', lead='Escriba una superficie en cualquier unidad para verla en todas las demás, o calcule la superficie de una parcela con sus coordenadas.',
  after='''<h2>Factores de conversión</h2><table><tr><th>Unidad</th><th>En metros cuadrados</th></tr><tr><td>1 hectárea</td><td>10.000 m² (= 100 áreas)</td></tr><tr><td>1 kilómetro cuadrado</td><td>1.000.000 m² = 100 hectáreas</td></tr><tr><td>1 acre</td><td>4.046,8564224 m² (exacto)</td></tr><tr><td>1 pie cuadrado</td><td>0,09290304 m² (exacto)</td></tr>
<tr><td>1 dunam métrico / dönüm</td><td>1.000 m²</td></tr><tr><td>1 dunam iraquí</td><td>2.500 m²</td></tr><tr><td>1 feddan (Egipto)</td><td>4.200,833 m² = 24 qirat</td></tr></table>
<h2>Superficie a partir de coordenadas</h2><p>La calculadora usa el método de coordenadas (fórmula del área de Gauss): superficie = la mitad del valor absoluto de Σ(x₁y₂ − x₂y₁) alrededor de la figura. Las coordenadas deben estar en metros en una proyección como UTM, no en latitud/longitud. Convierta antes con <a href="/learn/es/convert-wgs84-to-utm">WGS 84 a UTM</a>.</p>''',
  faq=[('¿Cuántos metros cuadrados tiene una hectárea?', '10.000 m², es decir, 100 áreas.'), ('¿Cuántas hectáreas son un acre?', 'Unas 0,405 hectáreas.'), ('¿Cuánto mide un dunam?', 'Un dunam métrico mide 1.000 m²; un dunam iraquí, 2.500 m².')]),
}
PAGES['land-area-calculator'] = {l: dict(title=a['title'], crumb=a['crumb'], desc=a['desc'], h1=a['h1'], eyebrow=a['eyebrow'], lead=a['lead'],
    body=area_calc(l) + a['after'] + '{{CTA}}', faq=a['faq'], app='geoconvert', related=['convert-wgs84-to-utm', 'convert-egypt-red-belt-wgs84', 'gisp-exam-guide'])
    for l, a in AREA.items()}
