# French, German and Spanish versions of the GISP exam guide, the GISP practice test and the drone GSD calculator (added 2026-12-17).
# Same facts as pages_gisp.py and pages_tools2.py (GISCI Exam Candidate Manual, August 2026; Pix4D overlap advice).
import pages_gisp as G
import pages_tools2 as T2
Q = G.Q
LANGS = ('fr', 'de', 'es')

# ---------------- GISP exam guide ----------------
WN = {
 'fr': ['Fondements conceptuels', 'Fondamentaux des données géospatiales', 'Cartographie et visualisation', 'Acquisition des données', 'Manipulation des données', 'Méthodes d’analyse', 'Conception et gestion des bases de données et des systèmes', 'Développement d’applications', 'Technologies géospatiales appliquées', 'Pratique professionnelle'],
 'de': ['Konzeptionelle Grundlagen', 'Grundlagen raumbezogener Daten', 'Kartografie und Visualisierung', 'Datenerfassung', 'Datenbearbeitung', 'Analysemethoden', 'Datenbank- und Systementwurf und -management', 'Anwendungsentwicklung', 'Angewandte Geotechnologien', 'Berufspraxis'],
 'es': ['Fundamentos conceptuales', 'Fundamentos de datos geoespaciales', 'Cartografía y visualización', 'Adquisición de datos', 'Manipulación de datos', 'Métodos analíticos', 'Diseño y gestión de bases de datos y sistemas', 'Desarrollo de aplicaciones', 'Tecnologías geoespaciales aplicadas', 'Práctica profesional'],
}
TH = {'fr': ('Domaine', 'Poids'), 'de': ('Wissensgebiet', 'Gewicht'), 'es': ('Área', 'Peso')}
PCT = {'fr': ' %', 'de': ' %', 'es': ' %'}

def wtable(l):
    return (f'<table><tr><th>{TH[l][0]}</th><th>{TH[l][1]}</th></tr>' +
            ''.join(f'<tr><td>{n} <span lang="en">({e})</span></td><td>{w}{PCT[l]}</td></tr>' for n, (e, w) in zip(WN[l], G.W)) + '</table>')

QZ = {
'fr': [Q('Combien de questions notées compte l’examen GISCI ?', ['60', '100', '150', '160'], 1, '100 questions notées plus jusqu’à 60 questions test non notées, en 4 heures.'),
       Q('Quel domaine a le poids le plus élevé ?', ['Méthodes d’analyse', 'Fondamentaux des données géospatiales', 'Cartographie et visualisation', 'Pratique professionnelle'], 1, 'Dans le référentiel 2026, les fondamentaux des données géospatiales pèsent 14 % ; la manipulation des données et les méthodes d’analyse suivent avec 12 % chacune.'),
       Q('Quelle est la largeur d’un fuseau UTM en longitude ?', ['3°', '6°', '10°', '15°'], 1, 'Les 60 fuseaux UTM font chacun 6° de longitude.'),
       Q('Quel est le code EPSG des coordonnées géographiques WGS 84 ?', ['3857', '4326', '32638', '4269'], 1, 'EPSG:4326 correspond à WGS 84 latitude/longitude ; 3857 est Web Mercator.'),
       Q('Un raster à cellules de 30 m couvre 3 km × 3 km. Combien de cellules ?', ['1 000', '9 000', '10 000', '90 000'], 2, '3 000 ÷ 30 = 100 cellules par côté, donc 100 × 100 = 10 000.'),
       Q('On choisit une projection conique d’Albers pour conserver…', ['Les formes', 'Les surfaces', 'Les directions', 'Les distances depuis un point'], 1, 'Albers est une projection équivalente, utilisée pour les statistiques de surface.'),
       Q('Sur une carte au 1:50 000, 2 cm sur la carte valent…', ['100 m', '500 m', '1 km', '10 km'], 2, '2 cm × 50 000 = 100 000 cm = 1 km.'),
       Q('Vous échouez deux fois de suite. Que se passe-t-il ?', ['Vous repassez le lendemain', 'Vous sautez une session avant de vous réinscrire', 'Vous attendez deux ans', 'Vous refaites votre portfolio'], 1, 'Après deux échecs consécutifs, le GISCI impose de sauter une session d’examen.')],
'de': [Q('Wie viele gewertete Fragen hat die GISCI-Prüfung?', ['60', '100', '150', '160'], 1, '100 gewertete Fragen plus bis zu 60 ungewertete Testfragen, in 4 Stunden.'),
       Q('Welches Wissensgebiet hat das größte Gewicht?', ['Analysemethoden', 'Grundlagen raumbezogener Daten', 'Kartografie und Visualisierung', 'Berufspraxis'], 1, 'Im Blueprint 2026 zählen die Grundlagen raumbezogener Daten 14 %; Datenbearbeitung und Analysemethoden folgen mit je 12 %.'),
       Q('Wie breit ist eine UTM-Zone in Längengraden?', ['3°', '6°', '10°', '15°'], 1, 'Die 60 UTM-Zonen sind jeweils 6° Länge breit.'),
       Q('Welcher EPSG-Code steht für geografische WGS-84-Koordinaten?', ['3857', '4326', '32638', '4269'], 1, 'EPSG:4326 ist WGS 84 Breite/Länge; 3857 ist Web Mercator.'),
       Q('Ein Raster mit 30-m-Zellen deckt 3 km × 3 km ab. Wie viele Zellen sind das?', ['1.000', '9.000', '10.000', '90.000'], 2, '3.000 ÷ 30 = 100 Zellen pro Seite, also 100 × 100 = 10.000.'),
       Q('Eine Albers-Kegelprojektion wählt man, um zu erhalten…', ['die Form', 'die Fläche', 'die Richtung', 'die Entfernung von einem Punkt'], 1, 'Albers ist flächentreu und wird für Flächenstatistiken genutzt.'),
       Q('Auf einer Karte 1:50.000 entsprechen 2 cm auf der Karte…', ['100 m', '500 m', '1 km', '10 km'], 2, '2 cm × 50.000 = 100.000 cm = 1 km.'),
       Q('Sie fallen zweimal hintereinander durch. Was passiert?', ['Wiederholung am nächsten Tag', 'Sie setzen einen Prüfungstermin aus, bevor Sie sich neu anmelden', 'Sie warten zwei Jahre', 'Sie müssen das Portfolio neu machen'], 1, 'Nach zwei Fehlversuchen in Folge verlangt GISCI, einen Prüfungstermin auszusetzen.')],
'es': [Q('¿Cuántas preguntas puntuables tiene el examen de GISCI?', ['60', '100', '150', '160'], 1, '100 preguntas puntuables más hasta 60 preguntas de prueba sin puntuar, en 4 horas.'),
       Q('¿Qué área tiene el mayor peso?', ['Métodos analíticos', 'Fundamentos de datos geoespaciales', 'Cartografía y visualización', 'Práctica profesional'], 1, 'En el temario 2026, fundamentos de datos geoespaciales pesa 14 %; manipulación de datos y métodos analíticos siguen con 12 % cada una.'),
       Q('¿Qué ancho tiene una zona UTM en longitud?', ['3°', '6°', '10°', '15°'], 1, 'Las 60 zonas UTM tienen 6° de longitud cada una.'),
       Q('¿Cuál es el código EPSG de las coordenadas geográficas WGS 84?', ['3857', '4326', '32638', '4269'], 1, 'EPSG:4326 es WGS 84 latitud/longitud; 3857 es Web Mercator.'),
       Q('Un ráster con celdas de 30 m cubre 3 km × 3 km. ¿Cuántas celdas son?', ['1.000', '9.000', '10.000', '90.000'], 2, '3.000 ÷ 30 = 100 celdas por lado, así que 100 × 100 = 10.000.'),
       Q('Una proyección cónica de Albers se elige para conservar…', ['La forma', 'El área', 'La dirección', 'La distancia desde un punto'], 1, 'Albers es una proyección equivalente, usada para estadísticas de superficie.'),
       Q('En un mapa a 1:50.000, 2 cm en el mapa equivalen a…', ['100 m', '500 m', '1 km', '10 km'], 2, '2 cm × 50.000 = 100.000 cm = 1 km.'),
       Q('Suspende el examen dos veces seguidas. ¿Qué pasa?', ['Lo repite al día siguiente', 'Debe saltarse una convocatoria antes de volver a inscribirse', 'Espera dos años', 'Rehace el portafolio'], 1, 'Tras dos suspensos seguidos, GISCI exige saltarse una convocatoria.')],
}

GUIDE = {
'fr': lambda: f'''<p>La certification <b>GISP</b> (Certified GIS Professional) du GIS Certification Institute (GISCI) comporte deux parties : un <b>portfolio</b> (formation, expérience et contributions) et l’<b>examen de connaissances techniques géospatiales</b> (Geospatial Core Technical Knowledge Exam).</p>
<h2>L’examen en bref</h2>
<ul><li><b>Questions :</b> 100 notées plus jusqu’à 60 questions test non notées.</li><li><b>Durée :</b> 4 heures, y compris un court tutoriel et un questionnaire.</li>
<li><b>Format :</b> sur ordinateur, surveillé par Pearson VUE.</li><li><b>Frais :</b> 250 USD par tentative, le même prix dans tous les pays, non remboursables.</li><li><b>Réussite :</b> score pondéré de 73. Le résultat est réussite ou échec ; en cas d’échec, vous recevez un rapport par domaine.</li>
<li><b>Sessions :</b> deux fois par an, en juin et en décembre. La prochaine a lieu du 5 au 13 juin 2027 ; les inscriptions ouvrent le 1er février 2027.</li>
<li><b>Nouvelle tentative :</b> à la session suivante ; après deux échecs de suite, il faut sauter une session.</li></ul>
<h2>Domaines et poids (référentiel 2026)</h2>{wtable('fr')}
<p>Dès la session de juin 2027, tous les examens suivent le référentiel 2026 ; celui de 2019 s’est arrêté en décembre 2026. Les fondamentaux des données géospatiales sont le plus gros domaine, avec 14 % : systèmes de coordonnées, datums, projections, modèles de données et précision. Le nouveau domaine des technologies géospatiales appliquées (8 %) couvre le SIG dans le cloud et la GeoAI.</p>
<h2>Le portfolio</h2>
<p>Il faut <b>150 points</b> : au moins 30 pour la formation, 60 pour l’expérience professionnelle et 8 pour les contributions à la profession, plus 52 dans n’importe quelle catégorie. L’expérience doit couvrir au moins quatre ans. Vous avez jusqu’à six ans pour terminer la certification, à compter de votre première étape : dépôt du portfolio ou examen, selon ce qui vient en premier.</p>
<h2>Vérification rapide</h2><p>Huit questions sur les thèmes de l’examen. Testez les questions UTM et datum avec notre outil gratuit <a href="/fr/tools/geoconvert">GeoConvert</a>.</p>
{{{{QUIZ:main}}}}
<h2>Un plan de révision efficace</h2>
<ol><li>Commencez par les fondamentaux des données géospatiales et la manipulation des données : ensemble, plus d’un quart de l’examen.</li>
<li>Faites tôt un examen blanc chronométré pour repérer vos points faibles, puis révisez selon les poids.</li>
<li>Ne négligez pas la pratique professionnelle : les questions d’éthique et de normes sont des points rapides.</li></ol>
{{{{CTA}}}}''',
'de': lambda: f'''<p>Die <b>GISP</b>-Zertifizierung (Certified GIS Professional) des GIS Certification Institute (GISCI) hat zwei Teile: ein <b>Portfolio</b> aus Ausbildung, Erfahrung und Beiträgen sowie die <b>Prüfung zum geodatentechnischen Kernwissen</b> (Geospatial Core Technical Knowledge Exam).</p>
<h2>Die Prüfung im Überblick</h2>
<ul><li><b>Fragen:</b> 100 gewertete plus bis zu 60 ungewertete Testfragen.</li><li><b>Dauer:</b> 4 Stunden, inklusive kurzer Einführung und Umfrage.</li>
<li><b>Form:</b> am Computer, beaufsichtigt von Pearson VUE.</li><li><b>Gebühr:</b> 250 USD pro Versuch, in jedem Land gleich, nicht erstattungsfähig.</li><li><b>Bestehensgrenze:</b> skalierter Wert von 73. Ergebnis nur bestanden oder nicht bestanden; bei Nichtbestehen gibt es einen Bericht pro Wissensgebiet.</li>
<li><b>Termine:</b> zweimal im Jahr, im Juni und Dezember. Der nächste ist vom 5. bis 13. Juni 2027; die Anmeldung öffnet am 1. Februar 2027.</li>
<li><b>Wiederholung:</b> zum nächsten Termin; nach zwei Fehlversuchen in Folge einen Termin aussetzen.</li></ul>
<h2>Wissensgebiete und Gewichtung (Blueprint 2026)</h2>{wtable('de')}
<p>Ab dem Termin im Juni 2027 folgt jede Prüfung dem Blueprint 2026; der Blueprint 2019 endete mit Dezember 2026. Die Grundlagen raumbezogener Daten sind mit 14 % das größte Gebiet: Koordinatensysteme, Datums, Projektionen, Datenmodelle und Genauigkeit. Das neue Gebiet Angewandte Geotechnologien (8 %) umfasst Cloud-GIS und GeoAI.</p>
<h2>Das Portfolio</h2>
<p>Sie brauchen <b>150 Punkte</b>: mindestens 30 für Ausbildung, 60 für Berufserfahrung und 8 für Beiträge zum Berufsstand, dazu 52 aus beliebigen Kategorien. Die Erfahrung muss mindestens vier Jahre umfassen. Für die gesamte Zertifizierung haben Sie bis zu sechs Jahre ab Ihrem ersten Schritt: Portfolio-Einreichung oder Prüfung, je nachdem, was zuerst kommt.</p>
<h2>Kurzer Wissenstest</h2><p>Acht Fragen zu den Prüfungsthemen. Probieren Sie die UTM- und Datum-Fragen mit unserem kostenlosen Werkzeug <a href="/de/tools/geoconvert">GeoConvert</a> aus.</p>
{{{{QUIZ:main}}}}
<h2>Ein Lernplan, der funktioniert</h2>
<ol><li>Beginnen Sie mit den Grundlagen raumbezogener Daten und der Datenbearbeitung: zusammen über ein Viertel der Prüfung.</li>
<li>Machen Sie früh eine Probeprüfung auf Zeit, um Schwächen zu finden, und lernen Sie dann nach Gewichtung.</li>
<li>Überspringen Sie die Berufspraxis nicht: Fragen zu Ethik und Standards sind schnelle Punkte.</li></ol>
{{{{CTA}}}}''',
'es': lambda: f'''<p>La certificación <b>GISP</b> (Certified GIS Professional) del GIS Certification Institute (GISCI) tiene dos partes: un <b>portafolio</b> de formación, experiencia y contribuciones, y el <b>examen de conocimientos técnicos geoespaciales</b> (Geospatial Core Technical Knowledge Exam).</p>
<h2>El examen en resumen</h2>
<ul><li><b>Preguntas:</b> 100 puntuables más hasta 60 de prueba sin puntuar.</li><li><b>Tiempo:</b> 4 horas, con un breve tutorial y una encuesta.</li>
<li><b>Formato:</b> por ordenador, supervisado por Pearson VUE.</li><li><b>Tasa:</b> 250 USD por intento, igual en todos los países, no reembolsable.</li><li><b>Aprobado:</b> puntuación escalada de 73. El resultado es solo apto o no apto; si no aprueba, recibe un informe por área.</li>
<li><b>Convocatorias:</b> dos al año, en junio y diciembre. La próxima es del 5 al 13 de junio de 2027; la inscripción abre el 1 de febrero de 2027.</li>
<li><b>Repetición:</b> en la convocatoria siguiente; tras dos suspensos seguidos, hay que saltarse una.</li></ul>
<h2>Áreas y pesos (temario 2026)</h2>{wtable('es')}
<p>Desde la convocatoria de junio de 2027 todos los exámenes siguen el temario 2026; el de 2019 terminó en diciembre de 2026. Los fundamentos de datos geoespaciales son el área más grande, con 14 %: sistemas de coordenadas, datums, proyecciones, modelos de datos y precisión. La nueva área de tecnologías geoespaciales aplicadas (8 %) cubre el SIG en la nube y la GeoAI.</p>
<h2>El portafolio</h2>
<p>Necesita <b>150 puntos</b>: al menos 30 de formación, 60 de experiencia profesional y 8 de contribuciones a la profesión, más 52 de cualquier categoría. La experiencia debe ser de al menos cuatro años. Tiene hasta seis años para completar la certificación, contados desde su primer paso: presentar el portafolio o hacer el examen, lo que ocurra antes.</p>
<h2>Comprobación rápida</h2><p>Ocho preguntas sobre los temas del examen. Pruebe las de UTM y datum con nuestra herramienta gratuita <a href="/es/tools/geoconvert">GeoConvert</a>.</p>
{{{{QUIZ:main}}}}
<h2>Un plan de estudio que funciona</h2>
<ol><li>Empiece por los fundamentos de datos geoespaciales y la manipulación de datos: juntos son más de un cuarto del examen.</li>
<li>Haga pronto un simulacro cronometrado para ver sus puntos débiles y luego estudie según los pesos.</li>
<li>No deje la práctica profesional: las preguntas de ética y normas son puntos rápidos.</li></ol>
{{{{CTA}}}}''',
}

GF = {
'fr': [('Combien de questions compte l’examen GISP ?', '100 questions notées plus jusqu’à 60 questions test non notées, en 4 heures.'), ('Combien coûte l’examen GISP ?', '250 USD par tentative, le même prix dans tous les pays, non remboursables.'), ('Quelle est la note de réussite du GISP ?', 'Un score pondéré de 73 ; le résultat est seulement réussite ou échec.'), ('Quand a lieu le prochain examen GISP ?', 'Du 5 au 13 juin 2027, inscriptions à partir du 1er février 2027.')],
'de': [('Wie viele Fragen hat die GISP-Prüfung?', '100 gewertete Fragen plus bis zu 60 ungewertete Testfragen, in 4 Stunden.'), ('Was kostet die GISP-Prüfung?', '250 USD pro Versuch, in jedem Land gleich, nicht erstattungsfähig.'), ('Ab wann ist die GISP-Prüfung bestanden?', 'Ab einem skalierten Wert von 73; das Ergebnis lautet nur bestanden oder nicht bestanden.'), ('Wann ist die nächste GISP-Prüfung?', 'Vom 5. bis 13. Juni 2027, Anmeldung ab 1. Februar 2027.')],
'es': [('¿Cuántas preguntas tiene el examen GISP?', '100 preguntas puntuables más hasta 60 de prueba sin puntuar, en 4 horas.'), ('¿Cuánto cuesta el examen GISP?', '250 USD por intento, igual en todos los países, no reembolsable.'), ('¿Con cuánto se aprueba el GISP?', 'Con una puntuación escalada de 73; el resultado es solo apto o no apto.'), ('¿Cuándo es el próximo examen GISP?', 'Del 5 al 13 de junio de 2027, con inscripción desde el 1 de febrero de 2027.')],
}
GT = {
 'fr': ('Guide de l’examen GISP 2027 : format, 10 domaines et portfolio', 'Guide de l’examen GISP', 'Tout sur l’examen GISP du GISCI : 100 questions notées en 4 heures, 250 USD, les 10 domaines et leurs poids, le portfolio de 150 points, la session de juin 2027 et des questions gratuites.', 'Guide de l’examen GISP : format, poids et questions', 'GISCI · GISP', 'L’examen, le portfolio et une vérification rapide, d’après le manuel du candidat du GISCI (août 2026).'),
 'de': ('GISP-Prüfung 2027: Format, 10 Wissensgebiete und Portfolio', 'Leitfaden GISP-Prüfung', 'Alles zur GISP-Prüfung des GISCI: 100 gewertete Fragen in 4 Stunden, 250 USD, die 10 Wissensgebiete und ihre Gewichtung, das 150-Punkte-Portfolio, Termin Juni 2027 und kostenlose Übungsfragen.', 'Leitfaden zur GISP-Prüfung: Format, Gewichtung und Übungsfragen', 'GISCI · GISP', 'Prüfung, Portfolio und ein kurzer Wissenstest, nach dem Kandidatenhandbuch des GISCI (August 2026).'),
 'es': ('Guía del examen GISP 2027: formato, 10 áreas y portafolio', 'Guía del examen GISP', 'Todo sobre el examen GISP de GISCI: 100 preguntas puntuables en 4 horas, 250 USD, las 10 áreas y sus pesos, el portafolio de 150 puntos, la convocatoria de junio de 2027 y preguntas gratis.', 'Guía del examen GISP: formato, pesos y preguntas', 'GISCI · GISP', 'El examen, el portafolio y una comprobación rápida, según el manual del candidato de GISCI (agosto de 2026).'),
}

# ---------------- GISP practice test ----------------
PQ = {
'fr': [
 Q('« Tout interagit avec tout, mais les objets proches ont plus de relations que les objets éloignés » est connu comme…', ['La première loi de la géographie de Tobler', 'Le problème de l’unité spatiale modifiable', 'La loi de Snow', 'L’indice de Moran'], 0, 'C’est la première loi de la géographie de Waldo Tobler, base de l’autocorrélation spatiale et de l’interpolation.'),
 Q('Quel ellipsoïde le datum NAD83 utilise-t-il ?', ['Clarke 1866', 'WGS 84', 'GRS80', 'International 1924'], 2, 'NAD83 utilise GRS80 ; NAD27 utilisait Clarke 1866. GRS80 et WGS 84 diffèrent d’une fraction de millimètre sur le demi-petit axe.'),
 Q('En SIG vectoriel, la topologie décrit…', ['L’altitude des entités', 'Les relations spatiales comme l’adjacence, la connectivité et l’inclusion', 'Les couleurs d’une couche', 'Le format de fichier'], 1, 'La topologie enregistre les relations : quels polygones partagent une limite, quelles lignes se connectent, ce qui est contenu dans quoi.'),
 Q('Quelle méthode de classification met à peu près le même nombre d’entités dans chaque classe ?', ['Intervalles égaux', 'Seuils naturels (Jenks)', 'Quantiles', 'Écart type'], 2, 'La classification par quantiles répartit les entités en classes d’effectifs égaux.'),
 Q('Une carte choroplèthe de population par district doit en général montrer…', ['Les effectifs bruts', 'Une valeur normalisée comme les habitants par km²', 'Seulement les noms des districts', 'L’altitude'], 1, 'Les grands districts paraîtraient importants à cause de leur taille ; les choroplèthes utilisent des taux ou des densités.'),
 Q('Quelle technique GNSS donne une position centimétrique en temps réel avec des corrections d’une station de base ?', ['Positionnement autonome', 'RTK', 'Différentiel sur le code seulement', 'Navigation à l’estime'], 1, 'Le RTK (Real-Time Kinematic) utilise des corrections de phase porteuse d’une base ou d’un réseau pour une précision centimétrique.'),
 Q('Le LiDAR aéroporté mesure la distance grâce…', ['À la parallaxe stéréo entre photos', 'Au temps de trajet des impulsions laser', 'À la seule phase de rétrodiffusion radar', 'À l’émission thermique'], 1, 'Le LiDAR chronomètre l’aller-retour de chaque impulsion laser pour calculer la distance.'),
 Q('Vous reprojetez un raster d’occupation du sol (codes de classes). Quelle méthode de rééchantillonnage choisir ?', ['Bilinéaire', 'Convolution cubique', 'Plus proche voisin', 'Moyenne'], 2, 'Le plus proche voisin conserve les valeurs de classe ; les autres inventeraient des codes moyens.'),
 Q('Transformer des adresses postales en coordonnées s’appelle…', ['Géoréférencement', 'Géocodage', 'Rubber sheeting', 'Numérisation'], 1, 'Le géocodage associe des adresses à des positions. Le géoréférencement cale une image ou une carte scannée sur des coordonnées.'),
 Q('Quelle superposition ne garde que les zones communes aux deux couches ?', ['Union', 'Intersection', 'Effacement', 'Fusion'], 1, 'L’intersection ne garde que les zones qui se recouvrent ; l’union garde tout.'),
 Q('Quelle méthode d’interpolation donne aussi une estimation statistique de l’erreur de prédiction ?', ['IDW', 'Voisin naturel', 'Krigeage', 'Spline'], 2, 'Le krigeage est géostatistique et produit une surface d’erreur type de prédiction.'),
 Q('Avec quel type d’index construit-on en général les index spatiaux PostGIS ?', ['B-tree', 'Hash', 'GiST', 'Bitmap'], 2, 'PostGIS utilise GiST (index de type R-tree) pour les colonnes de géométrie.'),
 Q('Quel service web de l’OGC renvoie des entités vectorielles et non des images ?', ['WMS', 'WMTS', 'WFS', 'WCS'], 2, 'WFS sert des entités ; WMS et WMTS des images ; WCS des couvertures comme les rasters.'),
 Q('Quel format ouvert de l’OGC stocke vecteurs et rasters dans un seul fichier SQLite ?', ['Shapefile', 'GeoPackage', 'KML', 'GeoJSON'], 1, 'GeoPackage (.gpkg) est une norme OGC fondée sur SQLite.'),
 Q('La précision planimétrique est le plus souvent exprimée par…', ['L’altitude moyenne', 'L’EMQ (RMSE)', 'Le kappa', 'Le R²'], 1, 'L’erreur moyenne quadratique par rapport à des points de contrôle indépendants est la mesure habituelle, par exemple dans les normes ASPRS.'),
],
'de': [
 Q('„Alles hängt mit allem zusammen, aber nahe Dinge stärker als entfernte“ ist bekannt als…', ['Toblers erstes Gesetz der Geografie', 'Problem der veränderbaren Gebietseinheit (MAUP)', 'Snows Gesetz', 'Morans I'], 0, 'Das ist Waldo Toblers erstes Gesetz der Geografie, die Grundlage für räumliche Autokorrelation und Interpolation.'),
 Q('Welches Ellipsoid verwendet das Datum NAD83?', ['Clarke 1866', 'WGS 84', 'GRS80', 'International 1924'], 2, 'NAD83 nutzt GRS80; NAD27 nutzte Clarke 1866. GRS80 und WGS 84 unterscheiden sich in der kleinen Halbachse um Bruchteile eines Millimeters.'),
 Q('Im Vektor-GIS beschreibt Topologie…', ['die Höhe von Objekten', 'räumliche Beziehungen wie Nachbarschaft, Verbindung und Enthaltensein', 'das Farbschema eines Layers', 'das Dateiformat'], 1, 'Topologie speichert Beziehungen: welche Polygone eine Grenze teilen, welche Linien verbunden sind, was worin liegt.'),
 Q('Welche Klassifizierung legt ungefähr gleich viele Objekte in jede Klasse?', ['Gleiche Intervalle', 'Natürliche Unterbrechungen (Jenks)', 'Quantile', 'Standardabweichung'], 2, 'Die Quantil-Klassifizierung teilt Objekte in Klassen mit gleicher Anzahl.'),
 Q('Eine Choroplethenkarte der Bevölkerung nach Bezirk sollte meist zeigen…', ['Absolute Einwohnerzahlen', 'Einen normierten Wert wie Einwohner pro km²', 'Nur Bezirksnamen', 'Die Höhe'], 1, 'Große Bezirke würden allein durch ihre Fläche wichtig wirken; Choroplethen nutzen Raten oder Dichten.'),
 Q('Welches GNSS-Verfahren liefert zentimetergenaue Positionen in Echtzeit mit Korrekturen einer Basisstation?', ['Autonome Einzelpunktbestimmung', 'RTK', 'Differenziell nur mit Code', 'Koppelnavigation'], 1, 'RTK (Real-Time Kinematic) nutzt Trägerphasenkorrekturen einer Basis oder eines Netzes für Zentimetergenauigkeit.'),
 Q('Luftgestütztes LiDAR misst Entfernungen über…', ['Stereoparallaxe zwischen Fotos', 'die Laufzeit von Laserimpulsen', 'nur die Radar-Rückstreuphase', 'Wärmestrahlung'], 1, 'LiDAR misst für jeden Laserimpuls Hin- und Rücklaufzeit und berechnet daraus die Entfernung.'),
 Q('Sie projizieren ein Landbedeckungsraster (Klassencodes) um. Welches Resampling nehmen Sie?', ['Bilinear', 'Kubische Faltung', 'Nächster Nachbar', 'Mittelwert'], 2, 'Nächster Nachbar behält die Klassenwerte; die anderen erzeugen gemittelte Codes ohne Bedeutung.'),
 Q('Das Umwandeln von Adressen in Kartenkoordinaten heißt…', ['Georeferenzierung', 'Geokodierung', 'Rubber Sheeting', 'Digitalisierung'], 1, 'Geokodierung ordnet Adressen Positionen zu. Georeferenzierung richtet ein Bild oder eine gescannte Karte an Koordinaten aus.'),
 Q('Welche Verschneidung behält nur die Flächen, die beiden Layern gemeinsam sind?', ['Union', 'Intersect', 'Erase', 'Merge'], 1, 'Intersect gibt nur überlappende Flächen aus; Union behält alles aus beiden.'),
 Q('Welches Interpolationsverfahren liefert auch eine statistische Schätzung des Vorhersagefehlers?', ['IDW', 'Natürlicher Nachbar', 'Kriging', 'Spline'], 2, 'Kriging ist geostatistisch und erzeugt eine Fläche des Standardfehlers der Vorhersage.'),
 Q('Mit welchem Indextyp werden räumliche Indizes in PostGIS meist angelegt?', ['B-tree', 'Hash', 'GiST', 'Bitmap'], 2, 'PostGIS nutzt GiST (ein R-Baum-artiger Index) für Geometriespalten.'),
 Q('Welcher OGC-Webdienst liefert Vektorobjekte statt Kartenbilder?', ['WMS', 'WMTS', 'WFS', 'WCS'], 2, 'WFS liefert Objekte; WMS und WMTS Bilder; WCS Coverages wie Raster.'),
 Q('Welches offene OGC-Format speichert Vektor- und Rasterdaten in einer einzigen SQLite-Datei?', ['Shapefile', 'GeoPackage', 'KML', 'GeoJSON'], 1, 'GeoPackage (.gpkg) ist ein OGC-Standard auf Basis von SQLite.'),
 Q('Die horizontale Lagegenauigkeit wird meist angegeben als…', ['mittlere Höhe', 'RMSE', 'Kappa', 'R²'], 1, 'Der mittlere quadratische Fehler gegenüber unabhängigen Kontrollpunkten ist das übliche Maß, etwa in den ASPRS-Standards.'),
],
'es': [
 Q('«Todo está relacionado con todo, pero las cosas cercanas están más relacionadas que las lejanas» se conoce como…', ['Primera ley de la geografía de Tobler', 'Problema de la unidad de área modificable', 'Ley de Snow', 'I de Moran'], 0, 'Es la primera ley de la geografía de Waldo Tobler, base de la autocorrelación espacial y la interpolación.'),
 Q('¿Qué elipsoide usa el datum NAD83?', ['Clarke 1866', 'WGS 84', 'GRS80', 'Internacional 1924'], 2, 'NAD83 usa GRS80; NAD27 usaba Clarke 1866. GRS80 y WGS 84 difieren en una fracción de milímetro en el semieje menor.'),
 Q('En SIG vectorial, la topología describe…', ['La altura de los elementos', 'Relaciones espaciales como adyacencia, conectividad e inclusión', 'Los colores de una capa', 'El formato de archivo'], 1, 'La topología guarda las relaciones: qué polígonos comparten límite, qué líneas se conectan y qué está dentro de qué.'),
 Q('¿Qué método de clasificación pone aproximadamente el mismo número de elementos en cada clase?', ['Intervalos iguales', 'Cortes naturales (Jenks)', 'Cuantiles', 'Desviación estándar'], 2, 'La clasificación por cuantiles reparte los elementos en clases con el mismo número.'),
 Q('Un mapa de coropletas de población por distrito debería mostrar normalmente…', ['La población bruta', 'Un valor normalizado como habitantes por km²', 'Solo los nombres de distrito', 'La altitud'], 1, 'Los distritos grandes parecerían importantes solo por su tamaño, así que las coropletas usan tasas o densidades.'),
 Q('¿Qué técnica GNSS da posiciones centimétricas en tiempo real con correcciones de una estación base?', ['Posicionamiento autónomo', 'RTK', 'Diferencial solo con código', 'Navegación por estima'], 1, 'RTK (Real-Time Kinematic) usa correcciones de fase portadora de una base o red para una precisión centimétrica.'),
 Q('El LiDAR aerotransportado mide distancias mediante…', ['La paralaje estereoscópica entre fotos', 'El tiempo de viaje de los pulsos láser', 'Solo la fase de retrodispersión radar', 'La emisión térmica'], 1, 'El LiDAR cronometra la ida y vuelta de cada pulso láser para calcular la distancia.'),
 Q('Va a reproyectar un ráster de cobertura del suelo (códigos de clase). ¿Qué remuestreo usa?', ['Bilineal', 'Convolución cúbica', 'Vecino más próximo', 'Promedio'], 2, 'El vecino más próximo conserva los valores de clase; los demás inventarían códigos promedio.'),
 Q('Convertir direcciones postales en coordenadas se llama…', ['Georreferenciación', 'Geocodificación', 'Rubber sheeting', 'Digitalización'], 1, 'La geocodificación asocia direcciones a ubicaciones. La georreferenciación ajusta una imagen o mapa escaneado a coordenadas.'),
 Q('¿Qué superposición conserva solo las zonas comunes a ambas capas?', ['Unión', 'Intersección', 'Borrar', 'Fusionar'], 1, 'La intersección devuelve solo las zonas solapadas; la unión conserva todo.'),
 Q('¿Qué método de interpolación da además una estimación estadística del error de predicción?', ['IDW', 'Vecino natural', 'Kriging', 'Spline'], 2, 'El kriging es geoestadístico y produce una superficie de error estándar de predicción.'),
 Q('¿Con qué tipo de índice se crean normalmente los índices espaciales en PostGIS?', ['B-tree', 'Hash', 'GiST', 'Bitmap'], 2, 'PostGIS usa GiST (un índice tipo R-tree) para columnas de geometría.'),
 Q('¿Qué servicio web OGC devuelve entidades vectoriales y no imágenes de mapa?', ['WMS', 'WMTS', 'WFS', 'WCS'], 2, 'WFS sirve entidades; WMS y WMTS imágenes; WCS coberturas como rásteres.'),
 Q('¿Qué formato abierto OGC guarda vectores y rásteres en un único archivo SQLite?', ['Shapefile', 'GeoPackage', 'KML', 'GeoJSON'], 1, 'GeoPackage (.gpkg) es un estándar OGC basado en SQLite.'),
 Q('La precisión posicional horizontal se expresa casi siempre como…', ['Altitud media', 'RMSE', 'Kappa', 'R²'], 1, 'El error cuadrático medio frente a puntos de control independientes es la medida habitual, por ejemplo en las normas ASPRS.'),
],
}
PT = {
'fr': dict(title='Test GISP gratuit : 15 questions avec explications', crumb='Test d’entraînement GISP',
  desc='Test GISP gratuit : 15 questions sur les domaines du GISCI (datums, cartographie, GNSS, LiDAR, superposition, krigeage, PostGIS, services OGC) avec explications.',
  h1='Test d’entraînement GISP : 15 questions gratuites', eyebrow='GISP · entraînement gratuit', lead='Une ou deux questions par domaine du GISCI, avec une courte explication après chaque réponse.',
  intro='Ce sont des questions originales écrites d’après les domaines du GISCI, pas des questions du vrai examen. L’examen réel compte 100 questions notées en 4 heures, réussi avec un score pondéré de 73 ; votre pourcentage ici n’est qu’un repère. L’examen est en anglais : habituez-vous aux termes.',
  more='Envie d’une vue d’ensemble ? Lisez le <a href="/learn/fr/gisp-exam-guide">guide de l’examen GISP</a>.'),
'de': dict(title='Kostenloser GISP-Übungstest: 15 Fragen mit Erklärungen', crumb='GISP-Übungstest',
  desc='Kostenloser GISP-Übungstest: 15 Fragen zu den GISCI-Wissensgebieten (Datums, Kartografie, GNSS, LiDAR, Verschneidung, Kriging, PostGIS, OGC-Dienste) mit Erklärungen.',
  h1='GISP-Übungstest: 15 kostenlose Fragen', eyebrow='GISP · kostenlos üben', lead='Ein bis zwei Fragen pro GISCI-Wissensgebiet, mit kurzer Erklärung nach jeder Antwort.',
  intro='Das sind eigene Fragen zu den GISCI-Wissensgebieten, keine Fragen aus der echten Prüfung. Die echte Prüfung hat 100 gewertete Fragen in 4 Stunden und ist ab einem skalierten Wert von 73 bestanden; Ihr Prozentwert hier ist nur ein grober Anhaltspunkt. Die Prüfung ist auf Englisch, gewöhnen Sie sich an die Begriffe.',
  more='Erst den Überblick? Lesen Sie den <a href="/learn/de/gisp-exam-guide">Leitfaden zur GISP-Prüfung</a>.'),
'es': dict(title='Test GISP gratis: 15 preguntas con explicaciones', crumb='Test de práctica GISP',
  desc='Test GISP gratis: 15 preguntas de las áreas de GISCI (datums, cartografía, GNSS, LiDAR, superposición, kriging, PostGIS, servicios OGC) con explicaciones.',
  h1='Test de práctica GISP: 15 preguntas gratis', eyebrow='GISP · práctica gratis', lead='Una o dos preguntas de cada área de GISCI, con una breve explicación tras cada respuesta.',
  intro='Son preguntas originales escritas según las áreas de GISCI, no preguntas del examen real. El examen real tiene 100 preguntas puntuables en 4 horas y se aprueba con una puntuación escalada de 73, así que su porcentaje aquí es solo orientativo. El examen es en inglés: acostúmbrese a los términos.',
  more='¿Quiere la visión completa primero? Lea la <a href="/learn/es/gisp-exam-guide">guía del examen GISP</a>.'),
}

# ---------------- GSD calculator ----------------
GL = {
 'fr': ('Largeur du capteur (mm)', 'Focale de l’objectif (mm)', 'Largeur de l’image (px)', 'Hauteur de l’image (px)', 'Hauteur de vol au-dessus du sol (m)', 'Recouvrement longitudinal (%)', 'Recouvrement latéral (%)', 'Surface à cartographier (hectares)', 'GSD visé (cm/px)',
        'GSD (cm/px)', 'Emprise transversale (m)', 'Emprise longitudinale (m)', 'Distance entre photos (m)', 'Distance entre lignes de vol (m)', 'Nombre approximatif de photos', 'Hauteur de vol pour le GSD visé (m)'),
 'de': ('Sensorbreite (mm)', 'Brennweite (mm)', 'Bildbreite (px)', 'Bildhöhe (px)', 'Flughöhe über Grund (m)', 'Längsüberlappung (%)', 'Querüberlappung (%)', 'Zu kartierende Fläche (Hektar)', 'Ziel-GSD (cm/px)',
        'GSD (cm/px)', 'Bildabdeckung quer (m)', 'Bildabdeckung längs (m)', 'Abstand zwischen Fotos (m)', 'Abstand zwischen Fluglinien (m)', 'Ungefähre Anzahl Fotos', 'Flughöhe für die Ziel-GSD (m)'),
 'es': ('Ancho del sensor (mm)', 'Distancia focal (mm)', 'Ancho de imagen (px)', 'Alto de imagen (px)', 'Altura de vuelo sobre el suelo (m)', 'Solape frontal (%)', 'Solape lateral (%)', 'Área a cartografiar (hectáreas)', 'GSD objetivo (cm/px)',
        'GSD (cm/px)', 'Huella transversal (m)', 'Huella longitudinal (m)', 'Distancia entre fotos (m)', 'Distancia entre líneas de vuelo (m)', 'Número aproximado de fotos', 'Altura de vuelo para el GSD objetivo (m)'),
}

def gsd_calc(l):
    L = GL[l]
    ids = ['g-sw', 'g-f', 'g-iw', 'g-ih', 'g-h', 'g-fo', 'g-so', 'g-ha', 'g-tg']
    vals = ['13.2', '8.8', '5472', '3648', '100', '80', '70', '10', '2']
    ins = ''.join(f'<label>{L[i]}<input id="{d}" type="text" inputmode="decimal" value="{v}"></label>' for i, (d, v) in enumerate(zip(ids, vals)))
    outs = ''.join(f'<tr><td>{L[9 + i]}</td><td><output data-o="{k}"></output></td></tr>' for i, k in enumerate(['gsd', 'fw', 'fh', 'dp', 'dl', 'n', 'ht']))
    return f'<div class="lc" id="gsd"><div class="lc-in">{ins}</div><table class="lc-table">{outs}</table></div>'

GS = {
'fr': dict(title='Calculateur GSD drone : hauteur de vol, recouvrement et photos', crumb='Calculateur GSD drone',
  desc='Calculateur gratuit pour la cartographie par drone : GSD selon la caméra et la hauteur, emprise de l’image, espacement des photos et des lignes selon le recouvrement, nombre de photos et hauteur pour un GSD visé.',
  h1='Calculateur GSD pour la cartographie par drone', eyebrow='Photogrammétrie · outil gratuit', lead='Planifiez un vol de levé : GSD, emprise, espacements, nombre de photos et hauteur nécessaire pour un GSD visé.',
  body='''<p>La <b>distance d’échantillonnage au sol (GSD)</b> est la taille d’un pixel de l’image sur le terrain. Elle fixe le niveau de détail de votre orthomosaïque et de votre modèle 3D.</p>
{CALC}
<h2>Les formules</h2><ul><li><b>GSD (cm/px)</b> = largeur du capteur (mm) × hauteur de vol (m) × 100 ÷ (focale (mm) × largeur de l’image (px))</li>
<li><b>Emprise</b> = GSD × largeur (ou hauteur) de l’image en pixels</li><li><b>Distance entre photos</b> = emprise longitudinale × (1 − recouvrement longitudinal)</li><li><b>Distance entre lignes</b> = emprise transversale × (1 − recouvrement latéral)</li></ul>
<p class="lp-note">Exemple (valeurs par défaut) : une caméra 1 pouce de 20 MP (capteur de 13,2 mm, focale 8,8 mm, 5472 × 3648 px) à 100 m donne un GSD de <b>2,74 cm/px</b> et une emprise de 150 × 100 m. Avec 80 % de recouvrement longitudinal et 70 % latéral, les photos sont à 20 m d’intervalle sur des lignes espacées de 45 m, soit environ 112 photos pour 10 ha. Pour un GSD de 2 cm, volez à environ 73 m.</p>
<h2>Quel recouvrement ?</h2><p>Pix4D recommande au moins <b>75 % longitudinal</b> et <b>60 % latéral</b> pour la cartographie courante ; forêts, cultures et eau demandent plus. Le nombre de photos est une estimation pour une zone rectangulaire ; ajoutez des lignes sur les bords.</p>
<p>Vérifiez la hauteur maximale autorisée dans votre pays : <a href="/learn/fr/drone-rules-usa">États-Unis</a>, <a href="/learn/fr/drone-rules-saudi-arabia">Arabie saoudite</a>, <a href="/learn/fr/drone-rules-uae">Émirats</a>, <a href="/learn/fr/drone-rules-egypt">Égypte</a>.</p>{{CTA}}''',
  faq=[('Quel GSD pour la cartographie ?', 'Cela dépend du travail : quelques centimètres par pixel sont courants pour les levés de chantier, et la précision atteignable est en général de 1 à 3 fois le GSD.'), ('Voler plus bas améliore-t-il le GSD ?', 'Oui. Le GSD est proportionnel à la hauteur : moitié moins haut donne un GSD deux fois plus fin, mais environ quatre fois plus de photos.')]),
'de': dict(title='GSD-Rechner für Drohnen: Flughöhe, Überlappung, Fotoanzahl', crumb='GSD-Rechner für Drohnen',
  desc='Kostenloser Rechner für Drohnenkartierung: Bodenauflösung (GSD) aus Kamera und Flughöhe, Bildabdeckung, Foto- und Linienabstand je nach Überlappung, Fotoanzahl und Flughöhe für eine Ziel-GSD.',
  h1='GSD-Rechner für die Drohnenkartierung', eyebrow='Photogrammetrie · kostenloses Werkzeug', lead='Planen Sie einen Vermessungsflug: GSD, Abdeckung, Abstände, Fotoanzahl und die nötige Höhe für eine Ziel-GSD.',
  body='''<p>Die <b>Bodenauflösung (Ground Sampling Distance, GSD)</b> ist die Größe eines Bildpixels am Boden. Sie bestimmt, wie viele Details Orthomosaik und 3D-Modell zeigen.</p>
{CALC}
<h2>Die Formeln</h2><ul><li><b>GSD (cm/px)</b> = Sensorbreite (mm) × Flughöhe (m) × 100 ÷ (Brennweite (mm) × Bildbreite (px))</li>
<li><b>Bildabdeckung</b> = GSD × Bildbreite (oder -höhe) in Pixeln</li><li><b>Abstand zwischen Fotos</b> = Abdeckung längs × (1 − Längsüberlappung)</li><li><b>Abstand zwischen Linien</b> = Abdeckung quer × (1 − Querüberlappung)</li></ul>
<p class="lp-note">Beispiel (Standardwerte): Eine 1-Zoll-Kamera mit 20 MP (Sensorbreite 13,2 mm, Brennweite 8,8 mm, 5472 × 3648 px) ergibt in 100 m eine GSD von <b>2,74 cm/px</b> und eine Abdeckung von 150 × 100 m. Mit 80 % Längs- und 70 % Querüberlappung liegen die Fotos 20 m auseinander auf Linien im Abstand von 45 m, etwa 112 Fotos für 10 ha. Für 2 cm GSD fliegen Sie auf etwa 73 m.</p>
<h2>Wie viel Überlappung?</h2><p>Pix4D empfiehlt für normale Kartierung mindestens <b>75 % längs</b> und <b>60 % quer</b>; Wald, Felder und Wasser brauchen mehr. Die Fotoanzahl ist eine Schätzung für ein Rechteck; planen Sie Zusatzlinien an den Rändern ein.</p>
<p>Prüfen Sie vor der Planung die zulässige Höhe in Ihrem Land: <a href="/learn/de/drone-rules-usa">USA</a>, <a href="/learn/de/drone-rules-saudi-arabia">Saudi-Arabien</a>, <a href="/learn/de/drone-rules-uae">VAE</a>, <a href="/learn/de/drone-rules-egypt">Ägypten</a>.</p>{{CTA}}''',
  faq=[('Welche GSD ist gut für die Kartierung?', 'Das hängt vom Auftrag ab: wenige Zentimeter pro Pixel sind bei Baustellenvermessung üblich, und die erreichbare Genauigkeit liegt meist beim 1- bis 3-Fachen der GSD.'), ('Verbessert tieferes Fliegen die GSD?', 'Ja. Die GSD wächst linear mit der Höhe: halbe Höhe ergibt halbe GSD, aber etwa viermal so viele Fotos.')]),
'es': dict(title='Calculadora GSD para drones: altura de vuelo, solape y fotos', crumb='Calculadora GSD para drones',
  desc='Calculadora gratis para cartografía con dron: GSD según cámara y altura, huella de la imagen, separación de fotos y líneas según el solape, número de fotos y altura para un GSD objetivo.',
  h1='Calculadora GSD para cartografía con dron', eyebrow='Fotogrametría · herramienta gratis', lead='Planifique un vuelo de levantamiento: GSD, huella, separaciones, número de fotos y la altura necesaria para un GSD objetivo.',
  body='''<p>La <b>distancia de muestreo en el terreno (GSD)</b> es el tamaño de un píxel de la imagen sobre el suelo. Determina el detalle de su ortomosaico y su modelo 3D.</p>
{CALC}
<h2>Las fórmulas</h2><ul><li><b>GSD (cm/px)</b> = ancho del sensor (mm) × altura de vuelo (m) × 100 ÷ (distancia focal (mm) × ancho de imagen (px))</li>
<li><b>Huella</b> = GSD × ancho (o alto) de la imagen en píxeles</li><li><b>Distancia entre fotos</b> = huella longitudinal × (1 − solape frontal)</li><li><b>Distancia entre líneas</b> = huella transversal × (1 − solape lateral)</li></ul>
<p class="lp-note">Ejemplo (valores por defecto): una cámara de 1 pulgada y 20 MP (sensor de 13,2 mm, focal de 8,8 mm, 5472 × 3648 px) a 100 m da un GSD de <b>2,74 cm/px</b> y una huella de 150 × 100 m. Con 80 % de solape frontal y 70 % lateral, las fotos van cada 20 m en líneas separadas 45 m, unas 112 fotos para 10 ha. Para un GSD de 2 cm, vuele a unos 73 m.</p>
<h2>¿Cuánto solape?</h2><p>Pix4D recomienda al menos <b>75 % frontal</b> y <b>60 % lateral</b> para cartografía general; bosques, cultivos y agua necesitan más. El número de fotos es una estimación para un área rectangular; añada líneas en los bordes.</p>
<p>Compruebe la altura máxima permitida en su país: <a href="/learn/es/drone-rules-usa">EE. UU.</a>, <a href="/learn/es/drone-rules-saudi-arabia">Arabia Saudí</a>, <a href="/learn/es/drone-rules-uae">Emiratos</a>, <a href="/learn/es/drone-rules-egypt">Egipto</a>.</p>{{CTA}}''',
  faq=[('¿Qué GSD conviene para cartografía?', 'Depende del trabajo: unos pocos centímetros por píxel es habitual en levantamientos de obra, y la precisión alcanzable suele ser de 1 a 3 veces el GSD.'), ('¿Volar más bajo mejora el GSD?', 'Sí. El GSD es proporcional a la altura: a la mitad de altura, la mitad de GSD, pero unas cuatro veces más fotos.')]),
}

PAGES = {
 'gisp-exam-guide': {l: dict(title=GT[l][0], crumb=GT[l][1], desc=GT[l][2], h1=GT[l][3], eyebrow=GT[l][4], lead=GT[l][5],
    body=GUIDE[l](), quizzes={'main': QZ[l]}, faq=GF[l], app='gisp', checked=G.C, sources=G.SRC,
    related=['gisp-practice-test', 'land-area-calculator', 'convert-wgs84-to-utm'], img='/assets/share/sa-gisp.jpg') for l in LANGS},
 'gisp-practice-test': {l: dict(title=PT[l]['title'], crumb=PT[l]['crumb'], desc=PT[l]['desc'], h1=PT[l]['h1'], eyebrow=PT[l]['eyebrow'], lead=PT[l]['lead'],
    body=f'<p>{PT[l]["intro"]}</p>{{{{QUIZ:main}}}}<p>{PT[l]["more"]}</p>{{{{CTA}}}}', quizzes={'main': PQ[l]}, app='gisp', checked=T2.C,
    sources=[T2.GISCI_INFO, T2.GISCI_ECM], related=['gisp-exam-guide', 'convert-wgs84-to-utm', 'land-area-calculator'], **{'pass': 0.73}) for l in LANGS},
 'gsd-calculator': {l: dict(title=GS[l]['title'], crumb=GS[l]['crumb'], desc=GS[l]['desc'], h1=GS[l]['h1'], eyebrow=GS[l]['eyebrow'], lead=GS[l]['lead'],
    body=GS[l]['body'].replace('{CALC}', gsd_calc(l)), faq=GS[l]['faq'], app='waypoint', checked=T2.C, sources=[T2.PIX4D],
    related=['drone-practice-test', 'drone-gaussian-splatting', 'drone-rules-saudi-arabia', 'land-area-calculator']) for l in LANGS},
}
