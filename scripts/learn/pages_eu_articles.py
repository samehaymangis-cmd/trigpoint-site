# French, German and Spanish versions of the two drone articles (Part 108 BVLOS, Gaussian Splatting).
# Same facts and sources as pages_articles.py, checked 2026-12-15.
import pages_articles as A

P108 = {
'fr': '''<p class="lp-note"><b>Situation au 15 décembre 2026 :</b> la Part 108 est toujours une <b>proposition de règle</b>. La règle finale est en examen à la Maison-Blanche (OIRA) depuis le 10 juillet 2026 et n’a pas été publiée avant la date limite du 7 décembre 2026 fixée par le Congrès. En attendant, les vols BVLOS aux États-Unis exigent toujours une dérogation Part 107 ou une autre autorisation de la FAA.</p>
<h2>Qu’est-ce que la Part 108 ?</h2>
<p>La Part 108 est la règle proposée par la FAA pour voler en drone <b>hors vue directe (BVLOS)</b> sans dérogation au cas par cas. La FAA a publié la proposition le 7 août 2025 (dossier FAA-2025-1908). Les commentaires ont fermé le 6 octobre 2025, puis la FAA les a rouverts 14 jours, jusqu’au 11 février 2026, sur l’ADS-B, la visibilité électronique et la détection-évitement.</p>
<h2>Calendrier</h2>
<ul><li><b>7 août 2025 :</b> proposition publiée au Federal Register.</li>
<li><b>6 oct. 2025 :</b> fin de la première période de commentaires.</li>
<li><b>28 janv. au 11 févr. 2026 :</b> commentaires rouverts sur la priorité de passage et la visibilité électronique.</li>
<li><b>10 juil. 2026 :</b> règle finale transmise à l’OIRA pour examen.</li>
<li><b>7 déc. 2026 :</b> la date limite de la section 930 du FAA Reauthorization Act of 2024 est passée sans règle finale (AVweb, 8 déc. 2026).</li></ul>
<h2>Ce que dit la proposition (peut changer dans la règle finale)</h2>
<ul><li><b>Permis et certificats :</b> les opérations à faible risque, avec une flotte, une masse et un périmètre limités, demanderaient un <b>permis</b> FAA ; les opérations à risque plus élevé, un <b>certificat d’exploitation</b>.</li>
<li><b>Masse :</b> certains appareils pourraient peser jusqu’à <b>1 320 lb</b> (environ 599 kg) charge utile comprise.</li>
<li><b>Altitude :</b> <b>400 ft</b> au plus au-dessus du sol, depuis des sites désignés à l’avance et à accès contrôlé.</li>
<li><b>Survol de personnes :</b> cinq catégories selon la densité de population, avec plus de limites quand la densité augmente ; pas de vol au-dessus de grands rassemblements en plein air.</li>
<li><b>Personnel :</b> un <b>superviseur des opérations</b> responsable de la sécurité et de la sûreté, et des <b>coordinateurs de vol</b> qui suivent les vols et interviennent si besoin. Aucun des deux rôles n’exigerait de licence de pilote ou de télépilote de la FAA.</li>
<li><b>Priorité de passage :</b> les drones céderaient le passage aux aéronefs habités qui émettent en ADS-B, détecteraient et éviteraient les autres aéronefs coopératifs, porteraient des feux et émettraient le Remote ID.</li>
<li><b>Usages cités par la FAA :</b> livraison de colis, agriculture, levés aériens, intérêt civique (dont la sécurité publique), loisirs et essais en vol.</li></ul>
<h2>Ce que cela change pour les géomètres et la cartographie</h2>
<p>Les longs travaux linéaires, comme les pipelines, les routes et les lignes électriques, seraient les grands gagnants si la règle finale garde les permis pour les opérations à faible risque : aujourd’hui, chacun demande sa propre dérogation. En attendant le texte final, planifiez avec la Part 107 et une dérogation, et gardez votre certificat Part 107 à jour.</p>
<p>Vous préparez la Part 107 ? Essayez le <a href="/learn/fr/drone-practice-test">test d’entraînement gratuit</a> et lisez les <a href="/learn/fr/drone-rules-usa">règles actuelles de la FAA</a>.</p>
{{CTA}}''',
'de': '''<p class="lp-note"><b>Stand 15. Dezember 2026:</b> Part 108 ist weiterhin ein <b>Regelentwurf</b>. Die endgültige Regel liegt seit dem 10. Juli 2026 zur Prüfung beim Weißen Haus (OIRA) und wurde nicht bis zur vom Kongress gesetzten Frist am 7. Dezember 2026 veröffentlicht. Bis dahin brauchen BVLOS-Flüge in den USA weiterhin eine Part-107-Ausnahmegenehmigung oder eine andere FAA-Genehmigung.</p>
<h2>Was ist Part 108?</h2>
<p>Part 108 ist der Regelentwurf der FAA für Drohnenflüge <b>außerhalb der Sichtweite (BVLOS)</b> ohne Einzelfallgenehmigung. Die FAA veröffentlichte den Entwurf am 7. August 2025 (Aktenzeichen FAA-2025-1908). Die Kommentarfrist endete am 6. Oktober 2025; die FAA öffnete sie für 14 Tage bis zum 11. Februar 2026 erneut, zu ADS-B, elektronischer Sichtbarkeit und Detect-and-Avoid.</p>
<h2>Zeitleiste</h2>
<ul><li><b>7. Aug. 2025:</b> Entwurf im Federal Register veröffentlicht.</li>
<li><b>6. Okt. 2025:</b> erste Kommentarfrist beendet.</li>
<li><b>28. Jan. bis 11. Feb. 2026:</b> Kommentare zu Vorflugrecht und elektronischer Sichtbarkeit erneut geöffnet.</li>
<li><b>10. Juli 2026:</b> endgültige Regel zur Prüfung an OIRA.</li>
<li><b>7. Dez. 2026:</b> Frist aus Abschnitt 930 des FAA Reauthorization Act of 2024 ohne endgültige Regel verstrichen (AVweb, 8. Dez. 2026).</li></ul>
<h2>Was der Entwurf vorsieht (kann sich in der endgültigen Regel ändern)</h2>
<ul><li><b>Genehmigung oder Zertifikat:</b> Einsätze mit geringerem Risiko, begrenzter Flotte, Masse und Umfang bräuchten eine FAA-<b>Genehmigung (Permit)</b>; Einsätze mit höherem Risiko ein <b>Betriebszertifikat</b>.</li>
<li><b>Masse:</b> manche Luftfahrzeuge dürften bis zu <b>1.320 lb</b> (etwa 599 kg) einschließlich Nutzlast wiegen.</li>
<li><b>Höhe:</b> höchstens <b>400 ft</b> über Grund, von vorab festgelegten Orten mit Zugangskontrolle.</li>
<li><b>Über Menschen:</b> fünf Kategorien nach Bevölkerungsdichte, mit mehr Auflagen bei höherer Dichte; keine Flüge über großen Menschenansammlungen im Freien.</li>
<li><b>Personal:</b> ein <b>Betriebsleiter</b>, verantwortlich für Sicherheit und Gefahrenabwehr, und <b>Flugkoordinatoren</b>, die Flüge überwachen und bei Bedarf eingreifen. Keine der beiden Rollen bräuchte eine FAA-Pilotenlizenz oder ein Fernpilotenzeugnis.</li>
<li><b>Vorflugrecht:</b> Drohnen würden bemannten Luftfahrzeugen mit ADS-B ausweichen, andere kooperative Luftfahrzeuge erkennen und meiden, Beleuchtung tragen und Remote ID senden.</li>
<li><b>Von der FAA genannte Einsätze:</b> Paketzustellung, Landwirtschaft, Luftbildvermessung, öffentliche Zwecke (einschließlich öffentlicher Sicherheit), Freizeit und Flugerprobung.</li></ul>
<h2>Was das für Vermesser und Kartierer bedeutet</h2>
<p>Lange Linienprojekte wie Pipelines, Straßen und Stromleitungen wären die klaren Gewinner, wenn die endgültige Regel Genehmigungen für Einsätze mit geringerem Risiko beibehält: Heute braucht jedes davon eine eigene Ausnahmegenehmigung. Bis der endgültige Text vorliegt, planen Sie mit Part 107 und Ausnahmegenehmigung und halten Ihr Part-107-Zeugnis gültig.</p>
<p>Sie lernen für Part 107? Probieren Sie den <a href="/learn/de/drone-practice-test">kostenlosen Übungstest</a> und lesen Sie die <a href="/learn/de/drone-rules-usa">aktuellen FAA-Regeln</a>.</p>
{{CTA}}''',
'es': '''<p class="lp-note"><b>Situación a 15 de diciembre de 2026:</b> la Part 108 sigue siendo una <b>propuesta de norma</b>. La norma final está en revisión en la Casa Blanca (OIRA) desde el 10 de julio de 2026 y no se publicó antes del plazo del 7 de diciembre de 2026 fijado por el Congreso. Mientras tanto, los vuelos BVLOS en EE. UU. siguen necesitando una exención de la Part 107 u otra autorización de la FAA.</p>
<h2>¿Qué es la Part 108?</h2>
<p>La Part 108 es la norma propuesta por la FAA para volar drones <b>más allá del alcance visual (BVLOS)</b> sin una exención caso por caso. La FAA publicó la propuesta el 7 de agosto de 2025 (expediente FAA-2025-1908). Los comentarios cerraron el 6 de octubre de 2025, y la FAA los reabrió 14 días, hasta el 11 de febrero de 2026, sobre ADS-B, visibilidad electrónica y detección y evasión.</p>
<h2>Cronología</h2>
<ul><li><b>7 ago. 2025:</b> propuesta publicada en el Federal Register.</li>
<li><b>6 oct. 2025:</b> cierre del primer periodo de comentarios.</li>
<li><b>28 ene. al 11 feb. 2026:</b> comentarios reabiertos sobre derecho de paso y visibilidad electrónica.</li>
<li><b>10 jul. 2026:</b> norma final enviada a la OIRA para revisión.</li>
<li><b>7 dic. 2026:</b> vence el plazo de la sección 930 de la FAA Reauthorization Act of 2024 sin norma final (AVweb, 8 dic. 2026).</li></ul>
<h2>Qué dice la propuesta (puede cambiar en la norma final)</h2>
<ul><li><b>Permisos y certificados:</b> las operaciones de menor riesgo, con flota, peso y alcance limitados, necesitarían un <b>permiso</b> de la FAA; las de mayor riesgo, un <b>certificado de operación</b>.</li>
<li><b>Peso:</b> algunas aeronaves podrían pesar hasta <b>1.320 lb</b> (unos 599 kg) con la carga útil.</li>
<li><b>Altura:</b> <b>400 ft</b> o menos sobre el terreno, desde lugares designados de antemano y con acceso controlado.</li>
<li><b>Sobre personas:</b> cinco categorías según la densidad de población, con más límites al aumentar la densidad; sin vuelos sobre grandes concentraciones al aire libre.</li>
<li><b>Personal:</b> un <b>supervisor de operaciones</b> responsable de la seguridad y la protección, y <b>coordinadores de vuelo</b> que vigilan los vuelos e intervienen si hace falta. Ninguno de los dos necesitaría licencia de piloto ni certificado de piloto remoto de la FAA.</li>
<li><b>Derecho de paso:</b> los drones cederían el paso a las aeronaves tripuladas que emiten ADS-B, detectarían y evitarían a otras aeronaves cooperativas, llevarían luces y emitirían Remote ID.</li>
<li><b>Usos que cita la FAA:</b> reparto de paquetes, agricultura, levantamientos aéreos, interés cívico (incluida la seguridad pública), ocio y ensayos en vuelo.</li></ul>
<h2>Qué significa para topógrafos y cartógrafos</h2>
<p>Los trabajos lineales largos, como oleoductos, carreteras y líneas eléctricas, serían los grandes beneficiados si la norma final mantiene los permisos para operaciones de menor riesgo: hoy cada uno necesita su propia exención. Hasta que salga el texto final, planifique con la Part 107 y una exención, y mantenga vigente su certificado Part 107.</p>
<p>¿Prepara la Part 107? Pruebe el <a href="/learn/es/drone-practice-test">test de práctica gratuito</a> y lea las <a href="/learn/es/drone-rules-usa">normas actuales de la FAA</a>.</p>
{{CTA}}''',
}

F108 = {
'fr': [('La Part 108 est-elle en vigueur ?', 'Non. Au 15 décembre 2026, la Part 108 est encore une proposition. La règle finale est en examen à l’OIRA depuis le 10 juillet 2026 et a manqué la date limite du 7 décembre 2026.'),
       ('Peut-on voler en BVLOS aux États-Unis aujourd’hui ?', 'Seulement avec une autorisation de la FAA, comme une dérogation Part 107. Une fois finale, la Part 108 supprimerait les dérogations au cas par cas.'),
       ('La Part 108 exige-t-elle un certificat de télépilote ?', 'Dans la proposition, ni le superviseur des opérations ni les coordinateurs de vol n’auraient besoin d’une licence de la FAA. La règle finale peut différer.')],
'de': [('Gilt Part 108 schon?', 'Nein. Am 15. Dezember 2026 ist Part 108 noch ein Entwurf. Die endgültige Regel liegt seit dem 10. Juli 2026 bei OIRA und hat die Frist am 7. Dezember 2026 verpasst.'),
       ('Darf ich heute in den USA BVLOS fliegen?', 'Nur mit einer FAA-Genehmigung wie einer Part-107-Ausnahmegenehmigung. Sobald Part 108 endgültig ist, entfielen die Einzelfallgenehmigungen.'),
       ('Braucht man für Part 108 ein Fernpilotenzeugnis?', 'Laut Entwurf bräuchten weder der Betriebsleiter noch die Flugkoordinatoren eine FAA-Lizenz. Die endgültige Regel kann abweichen.')],
'es': [('¿Está en vigor la Part 108?', 'No. A 15 de diciembre de 2026 la Part 108 sigue siendo una propuesta. La norma final está en la OIRA desde el 10 de julio de 2026 y no cumplió el plazo del 7 de diciembre de 2026.'),
       ('¿Puedo volar BVLOS hoy en EE. UU.?', 'Solo con una autorización de la FAA, como una exención de la Part 107. Cuando la Part 108 sea final, ya no harán falta exenciones caso por caso.'),
       ('¿La Part 108 exige certificado de piloto remoto?', 'En la propuesta, ni el supervisor de operaciones ni los coordinadores de vuelo necesitarían una licencia de la FAA. La norma final puede ser distinta.')],
}

GS = {
'fr': '''<p>Le <b>3D Gaussian Splatting (3DGS)</b> transforme des photos de drone ordinaires en une scène 3D que l’on parcourt en temps réel, avec des détails fins comme les feuilles, les câbles, le verre et les toits brillants qu’un maillage classique rend souvent flous.</p>
<h2>D’où vient la méthode</h2>
<p>La méthode a été publiée à SIGGRAPH 2023 par Kerbl, Kopanas, Leimkühler et Drettakis (Inria). Elle part des points épars que produit déjà le calibrage des caméras, représente la scène par des millions de petites gaussiennes 3D, les optimise sur les photos et affiche de nouvelles vues en temps réel : les auteurs indiquent 100 images/s ou plus en 1080p.</p>
<h2>Sa place dans un flux de travail drone</h2>
<ol><li>Faites une mission de cartographie normale avec un bon recouvrement, plus des passages obliques autour des objets hauts.</li>
<li>Alignez les photos comme d’habitude (structure from motion). Les mêmes positions de caméra et points épars alimentent l’étape de splatting.</li>
<li>Entraînez les gaussiennes, puis exportez la scène vers un visualiseur ou une carte web.</li></ol>
<p>La résolution au sol décide toujours du niveau de détail : planifiez d’abord la hauteur de vol avec le <a href="/learn/fr/gsd-calculator">calculateur de GSD</a>.</p>
<h2>Support commercial</h2>
<p>DJI Terra a ajouté la reconstruction 3DGS en juillet 2025 (DroneLife, 18 juillet 2025). La mise à jour DJI de juillet 2026 ajoute le calcul en grappe pour le 3DGS, accepte les tâches en lumière visible et nuage de points LiDAR, et exporte en TerraGS, PLY et 3D Tiles, avec une orthophoto automatique. Chaque nœud de calcul a besoin d’une licence Gaussian Splatting.</p>
<h2>Splats ou maillage : lequel pour un levé ?</h2>
<ul><li><b>Splats pour :</b> inspection visuelle, patrimoine, immobilier, présentations de chantier et jumeaux numériques destinés à être regardés.</li>
<li><b>Maillage, nuage de points et orthophoto pour :</b> mesures, volumes et DAO. Nous n’avons trouvé aucun chiffre de précision publié par DJI pour le 3DGS : vérifiez toute mesure sur des points d’appui au sol avant de vous y fier.</li></ul>
{{CTA}}''',
'de': '''<p><b>3D Gaussian Splatting (3DGS)</b> macht aus gewöhnlichen Drohnenfotos eine 3D-Szene, durch die man in Echtzeit fliegen kann, mit feinen Details wie Blättern, Leitungen, Glas und glänzenden Dächern, die ein klassisches Mesh oft verwischt.</p>
<h2>Woher das Verfahren kommt</h2>
<p>Das Verfahren wurde auf der SIGGRAPH 2023 von Kerbl, Kopanas, Leimkühler und Drettakis (Inria) veröffentlicht. Es startet mit den dünnen Punkten, die die Kamerakalibrierung ohnehin liefert, stellt die Szene als Millionen kleiner 3D-Gauß-Funktionen dar, optimiert sie an den Fotos und rendert neue Ansichten in Echtzeit: Die Autoren nennen 100 fps oder mehr bei 1080p.</p>
<h2>So passt es in einen Drohnen-Workflow</h2>
<ol><li>Fliegen Sie eine normale Kartierungsmission mit guter Überlappung, dazu Schrägaufnahmen um hohe Objekte.</li>
<li>Richten Sie die Fotos wie gewohnt aus (Structure from Motion). Dieselben Kamerapositionen und dünnen Punkte speisen den Splatting-Schritt.</li>
<li>Trainieren Sie die Gauß-Funktionen und exportieren Sie die Szene für einen Viewer oder eine Webkarte.</li></ol>
<p>Die Bodenauflösung bestimmt weiterhin den Detailgrad, planen Sie die Flughöhe also zuerst mit dem <a href="/learn/de/gsd-calculator">GSD-Rechner</a>.</p>
<h2>Kommerzielle Unterstützung</h2>
<p>DJI Terra hat im Juli 2025 die 3DGS-Rekonstruktion eingeführt (DroneLife, 18. Juli 2025). Das DJI-Update vom Juli 2026 bringt Cluster-Rechnen für 3DGS, akzeptiert Aufgaben mit sichtbarem Licht und LiDAR-Punktwolken und exportiert TerraGS, PLY und 3D Tiles, mit automatischem Orthofoto. Jeder Rechenknoten braucht eine Gaussian-Splatting-Lizenz.</p>
<h2>Splats oder Mesh: was für die Vermessung?</h2>
<ul><li><b>Splats für:</b> Sichtprüfung, Denkmalpflege, Immobilien, Baustellenpräsentationen und digitale Zwillinge zum Anschauen.</li>
<li><b>Mesh, Punktwolke und Orthofoto für:</b> Messungen, Volumen und CAD. Wir haben keine von DJI veröffentlichten Genauigkeitswerte für 3DGS gefunden, prüfen Sie Messungen also an Passpunkten, bevor Sie sich darauf verlassen.</li></ul>
{{CTA}}''',
'es': '''<p>El <b>3D Gaussian Splatting (3DGS)</b> convierte fotos normales de dron en una escena 3D que se recorre en tiempo real, con detalles finos como hojas, cables, cristal y tejados brillantes que una malla clásica suele difuminar.</p>
<h2>De dónde viene</h2>
<p>El método se publicó en SIGGRAPH 2023, de Kerbl, Kopanas, Leimkühler y Drettakis (Inria). Parte de los puntos dispersos que ya genera la calibración de cámaras, representa la escena como millones de pequeñas gaussianas 3D, las optimiza con las fotos y muestra vistas nuevas en tiempo real: los autores indican 100 fps o más a 1080p.</p>
<h2>Cómo encaja en un flujo de trabajo con dron</h2>
<ol><li>Vuele una misión de cartografía normal con buen solape, más pasadas oblicuas alrededor de los objetos altos.</li>
<li>Alinee las fotos como siempre (structure from motion). Las mismas posiciones de cámara y puntos dispersos alimentan el paso de splatting.</li>
<li>Entrene las gaussianas y exporte la escena a un visor o a un mapa web.</li></ol>
<p>La resolución en el terreno sigue decidiendo el detalle, así que planifique primero la altura de vuelo con la <a href="/learn/es/gsd-calculator">calculadora de GSD</a>.</p>
<h2>Soporte comercial</h2>
<p>DJI Terra añadió la reconstrucción 3DGS en julio de 2025 (DroneLife, 18 de julio de 2025). La actualización de DJI de julio de 2026 añade cálculo en clúster para 3DGS, acepta tareas de luz visible y de nube de puntos LiDAR, y exporta TerraGS, PLY y 3D Tiles, con ortofoto automática. Cada nodo de cálculo necesita una licencia de Gaussian Splatting.</p>
<h2>Splats o malla: ¿cuál para topografía?</h2>
<ul><li><b>Splats para:</b> inspección visual, patrimonio, inmobiliario, presentaciones de obra y gemelos digitales para mirar.</li>
<li><b>Malla, nube de puntos y ortofoto para:</b> mediciones, volúmenes y CAD. No encontramos cifras de precisión publicadas por DJI para el 3DGS, así que compruebe cualquier medida con puntos de control antes de fiarse de ella.</li></ul>
{{CTA}}''',
}

FGS = {
'fr': [('Peut-on mesurer sur un modèle Gaussian Splatting ?', 'Considérez-le comme un modèle visuel. Nous n’avons trouvé aucun chiffre de précision publié par DJI pour le 3DGS : vérifiez toute mesure sur des points d’appui et utilisez le maillage, le nuage de points ou l’orthophoto pour les livrables de levé.'),
       ('Quel logiciel produit des splats à partir de photos de drone ?', 'DJI Terra gère la reconstruction 3DGS depuis juillet 2025 et exporte en TerraGS, PLY et 3D Tiles. Le code de recherche d’origine vient d’Inria (SIGGRAPH 2023).')],
'de': [('Kann ich auf einem Gaussian-Splatting-Modell messen?', 'Behandeln Sie es als Anschauungsmodell. Wir haben keine von DJI veröffentlichten Genauigkeitswerte für 3DGS gefunden; prüfen Sie Messungen an Passpunkten und nutzen Sie Mesh, Punktwolke oder Orthofoto für Vermessungsergebnisse.'),
       ('Welche Software erzeugt Splats aus Drohnenfotos?', 'DJI Terra unterstützt die 3DGS-Rekonstruktion seit Juli 2025 und exportiert TerraGS, PLY und 3D Tiles. Der ursprüngliche Forschungscode stammt von Inria (SIGGRAPH 2023).')],
'es': [('¿Se puede medir sobre un modelo de Gaussian Splatting?', 'Trátelo como un modelo visual. No encontramos cifras de precisión publicadas por DJI para el 3DGS; compruebe cualquier medida con puntos de control y use la malla, la nube de puntos o la ortofoto para los entregables topográficos.'),
       ('¿Qué software crea splats a partir de fotos de dron?', 'DJI Terra admite la reconstrucción 3DGS desde julio de 2025 y exporta TerraGS, PLY y 3D Tiles. El código de investigación original es de Inria (SIGGRAPH 2023).')],
}

T108 = {
 'fr': ('Règle FAA Part 108 (BVLOS) : où en est-elle et que propose-t-elle', 'Part 108 BVLOS',
        'La Part 108 est-elle finale ? Situation au 15 déc. 2026, calendrier et proposition de la FAA : permis ou certificat, 1 320 lb, 400 ft, superviseur des opérations, priorité ADS-B.',
        'Part 108 : la règle BVLOS de la FAA, situation et proposition', 'FAA · Proposition 14 CFR Part 108',
        'Toujours pas finale après la date limite de décembre 2026. Où elle en est et ce que la proposition changerait.'),
 'de': ('FAA Part 108 (BVLOS): Stand und Inhalt des Regelentwurfs', 'Part 108 BVLOS',
        'Ist Part 108 endgültig? Stand 15. Dez. 2026, Zeitleiste und der FAA-Entwurf: Genehmigung oder Zertifikat, 1.320 lb, 400 ft, Betriebsleiter, ADS-B-Vorflugrecht.',
        'Part 108: die BVLOS-Regel der FAA, Stand und Entwurf', 'FAA · Entwurf 14 CFR Part 108',
        'Auch nach der Frist im Dezember 2026 nicht endgültig. Wo sie steht und was der Entwurf ändern würde.'),
 'es': ('Norma FAA Part 108 (BVLOS): situación y qué propone', 'Part 108 BVLOS',
        '¿Es definitiva la Part 108? Situación a 15 dic. 2026, cronología y lo que propuso la FAA: permiso o certificado, 1.320 lb, 400 ft, supervisor de operaciones, prioridad ADS-B.',
        'Part 108: la norma BVLOS de la FAA, situación y propuesta', 'FAA · Propuesta 14 CFR Part 108',
        'Sigue sin ser definitiva tras el plazo de diciembre de 2026. Dónde está y qué cambiaría la propuesta.'),
}
TGS = {
 'fr': ('Gaussian Splatting à partir de photos de drone : méthode, DJI Terra', 'Gaussian Splatting',
        'Ce qu’est le 3D Gaussian Splatting, comment créer des splats à partir de photos de drone, ce qu’exporte DJI Terra (TerraGS, PLY, 3D Tiles) et quand garder le maillage pour mesurer.',
        '3D Gaussian Splatting à partir de photos de drone', '3DGS · Cartographie par drone',
        'De la 3D photoréaliste à partir d’un vol de cartographie normal, et pourquoi elle ne remplace pas encore le maillage pour mesurer.'),
 'de': ('Gaussian Splatting aus Drohnenfotos: Workflow, DJI Terra, Grenzen', 'Gaussian Splatting',
        'Was 3D Gaussian Splatting ist, wie Sie Splats aus Drohnenfotos erzeugen, was DJI Terra exportiert (TerraGS, PLY, 3D Tiles) und wann Sie für Messungen beim Mesh bleiben.',
        '3D Gaussian Splatting aus Drohnenfotos', '3DGS · Drohnenkartierung',
        'Fotorealistisches 3D aus einem normalen Kartierungsflug, und warum es das Mesh für Messungen noch nicht ersetzt.'),
 'es': ('Gaussian Splatting con fotos de dron: flujo, DJI Terra y límites', 'Gaussian Splatting',
        'Qué es el 3D Gaussian Splatting, cómo crear splats con fotos de dron, qué exporta DJI Terra (TerraGS, PLY, 3D Tiles) y cuándo quedarse con la malla para medir.',
        '3D Gaussian Splatting con fotos de dron', '3DGS · Cartografía con dron',
        '3D fotorrealista a partir de un vuelo de cartografía normal, y por qué aún no sustituye a la malla para medir.'),
}

def _p(t, body, faq, src, rel):
    return dict(title=t[0], crumb=t[1], desc=t[2], h1=t[3], eyebrow=t[4], lead=t[5], body=body, faq=faq,
                app='waypoint', checked=A.C, sources=src, related=rel, img='/assets/share/us-drone.jpg')

PAGES = {
 'drone-part-108-bvlos': {l: _p(T108[l], P108[l], F108[l], A.SRC_108, A.REL_108) for l in ('fr', 'de', 'es')},
 'drone-gaussian-splatting': {l: _p(TGS[l], GS[l], FGS[l], A.SRC_GS, A.REL_GS) for l in ('fr', 'de', 'es')},
}
