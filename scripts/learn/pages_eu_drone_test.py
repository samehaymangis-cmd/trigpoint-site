# French, German and Spanish versions of the free drone licence practice test (added 2026-12-17).
# Same 17 questions, answers and sections as pages_drone_test.py; practice questions, not official exam questions.
import pages_drone_test as D
Q = D.Q
LANGS = ('fr', 'de', 'es')
US = {'fr': 'États-Unis', 'de': 'USA', 'es': 'EE. UU.'}
SA = {'fr': 'Arabie saoudite', 'de': 'Saudi-Arabien', 'es': 'Arabia Saudí'}
AE = {'fr': 'Émirats', 'de': 'VAE', 'es': 'Emiratos'}

# (country, cite, answer index, {lang: (question, options, why)})
RAW = [
 (US, '14 CFR 107.51(b)', 1, {
  'fr': ('Selon la Part 107, quelle est l’altitude maximale d’un petit drone, hors du rayon de 400 ft autour d’une structure ?', ['200 ft au-dessus du sol', '400 ft au-dessus du sol', '500 ft au-dessus du sol', '1 200 ft au-dessus du niveau de la mer'], 'Pas plus de 400 ft au-dessus du sol, sauf dans un rayon de 400 ft autour d’une structure et pas plus de 400 ft au-dessus de son sommet.'),
  'de': ('Wie hoch darf eine kleine Drohne nach Part 107 höchstens fliegen, außerhalb von 400 ft um ein Bauwerk?', ['200 ft über Grund', '400 ft über Grund', '500 ft über Grund', '1.200 ft über Meereshöhe'], 'Nicht höher als 400 ft über Grund, außer im Umkreis von 400 ft um ein Bauwerk und höchstens 400 ft über dessen Spitze.'),
  'es': ('Según la Parte 107, ¿cuál es la altitud máxima de un dron pequeño, fuera del radio de 400 ft de una estructura?', ['200 ft sobre el suelo', '400 ft sobre el suelo', '500 ft sobre el suelo', '1.200 ft sobre el nivel del mar'], 'No más de 400 ft sobre el suelo, salvo dentro de un radio de 400 ft de una estructura y sin superar 400 ft sobre su punto más alto.')}),
 (US, '14 CFR 107.51(a)', 1, {
  'fr': ('Quelle est la vitesse sol maximale autorisée ?', ['60 nœuds', '87 nœuds (100 mph)', '100 nœuds', '120 nœuds'], 'La limite est de 87 nœuds, soit 100 miles par heure.'),
  'de': ('Wie hoch ist die zulässige Höchstgeschwindigkeit über Grund?', ['60 Knoten', '87 Knoten (100 mph)', '100 Knoten', '120 Knoten'], 'Die Grenze liegt bei 87 Knoten, also 100 Meilen pro Stunde.'),
  'es': ('¿Cuál es la velocidad máxima respecto al suelo?', ['60 nudos', '87 nudos (100 mph)', '100 nudos', '120 nudos'], 'El límite es 87 nudos, es decir, 100 millas por hora.')}),
 (US, '14 CFR 107.51(c)', 1, {
  'fr': ('Quelle est la visibilité minimale depuis la station de contrôle ?', ['1 mile terrestre', '3 miles terrestres', '5 miles terrestres', '3 milles nautiques'], 'La visibilité doit être d’au moins 3 miles terrestres depuis la station de contrôle.'),
  'de': ('Welche Mindestsicht ist von der Kontrollstation aus nötig?', ['1 Meile', '3 Meilen', '5 Meilen', '3 Seemeilen'], 'Die Flugsicht muss von der Kontrollstation aus mindestens 3 (Land-)Meilen betragen.'),
  'es': ('¿Cuál es la visibilidad mínima desde la estación de control?', ['1 milla terrestre', '3 millas terrestres', '5 millas terrestres', '3 millas náuticas'], 'La visibilidad debe ser de al menos 3 millas terrestres desde la estación de control.')}),
 (US, '14 CFR 107.51(d)', 0, {
  'fr': ('À quelle distance des nuages le drone doit-il rester ?', ['500 ft en dessous et 2 000 ft à l’horizontale', '1 000 ft en dessous et 1 mile à l’horizontale', '500 ft en dessous et 1 000 ft à l’horizontale', 'Hors des nuages seulement'], 'Restez au moins 500 ft sous le nuage et à 2 000 ft à l’horizontale.'),
  'de': ('Welchen Abstand muss die Drohne zu Wolken halten?', ['500 ft darunter und 2.000 ft horizontal', '1.000 ft darunter und 1 Meile horizontal', '500 ft darunter und 1.000 ft horizontal', 'Nur außerhalb der Wolken'], 'Mindestens 500 ft unter der Wolke und 2.000 ft horizontal Abstand.'),
  'es': ('¿A qué distancia de las nubes debe mantenerse el dron?', ['500 ft por debajo y 2.000 ft en horizontal', '1.000 ft por debajo y 1 milla en horizontal', '500 ft por debajo y 1.000 ft en horizontal', 'Solo fuera de las nubes'], 'Al menos 500 ft por debajo de la nube y 2.000 ft en horizontal.')}),
 (US, '14 CFR 107.9', 1, {
  'fr': ('Un vol cause 650 USD de dégâts matériels (hors drone). Dans quel délai faut-il le déclarer à la FAA ?', ['Sous 24 heures', 'Sous 10 jours', 'Sous 30 jours', 'Aucune déclaration'], 'Déclarez sous 10 jours toute blessure grave, perte de connaissance ou dégât de plus de 500 USD à un bien autre que le drone.'),
  'de': ('Ein Flug verursacht 650 USD Sachschaden (ohne die Drohne). Bis wann ist er der FAA zu melden?', ['Binnen 24 Stunden', 'Binnen 10 Tagen', 'Binnen 30 Tagen', 'Keine Meldung nötig'], 'Binnen 10 Tagen melden: schwere Verletzung, Bewusstlosigkeit oder Schaden über 500 USD an anderem Eigentum als der Drohne.'),
  'es': ('Un vuelo causa daños materiales de 650 USD (sin contar el dron). ¿En qué plazo hay que informar a la FAA?', ['En 24 horas', 'En 10 días', 'En 30 días', 'No hace falta informar'], 'Informe en 10 días de toda lesión grave, pérdida de conocimiento o daño de más de 500 USD a bienes distintos del dron.')}),
 (US, '14 CFR 107.29', 2, {
  'fr': ('Pour voler de nuit, les feux anticollision doivent être visibles à au moins…', ['1 mile terrestre', '2 miles terrestres', '3 miles terrestres', '5 miles terrestres'], 'Le vol de nuit exige des feux visibles à au moins 3 miles terrestres, avec une fréquence de clignotement suffisante.'),
  'de': ('Für Nachtflüge müssen die Antikollisionslichter sichtbar sein auf mindestens…', ['1 Meile', '2 Meilen', '3 Meilen', '5 Meilen'], 'Nachtflüge brauchen Lichter, die auf mindestens 3 Meilen sichtbar sind, mit ausreichender Blinkfrequenz.'),
  'es': ('Para volar de noche, las luces anticolisión deben verse a al menos…', ['1 milla terrestre', '2 millas terrestres', '3 millas terrestres', '5 millas terrestres'], 'El vuelo nocturno exige luces visibles a al menos 3 millas terrestres, con una frecuencia de destello suficiente.')}),
 (US, '14 CFR 107.65', 1, {
  'fr': ('À quelle fréquence le pilote à distance doit-il suivre la formation périodique ?', ['Tous les 12 mois', 'Tous les 24 mois', 'Tous les 36 mois', 'Jamais'], 'La formation périodique (gratuite en ligne sur FAA Safety) doit dater de moins de 24 mois civils.'),
  'de': ('Wie oft muss ein Fernpilot die Wiederholungsschulung absolvieren?', ['Alle 12 Monate', 'Alle 24 Monate', 'Alle 36 Monate', 'Nie'], 'Die Wiederholungsschulung (kostenlos online bei FAA Safety) muss innerhalb der letzten 24 Kalendermonate liegen.'),
  'es': ('¿Cada cuánto debe el piloto remoto hacer la formación periódica?', ['Cada 12 meses', 'Cada 24 meses', 'Cada 36 meses', 'Nunca'], 'La formación periódica (gratis en línea en FAA Safety) debe haberse hecho en los últimos 24 meses naturales.')}),
 (US, '14 CFR 107.3', 1, {
  'fr': ('La Part 107 couvre les drones qui pèsent…', ['Moins de 25 kg', 'Moins de 55 lb', 'Moins de 250 g', 'Jusqu’à 150 kg'], 'Un petit aéronef sans pilote pèse moins de 55 livres au décollage, tout compris.'),
  'de': ('Part 107 gilt für Drohnen mit einem Gewicht von…', ['Unter 25 kg', 'Unter 55 lb', 'Unter 250 g', 'Bis 150 kg'], 'Ein kleines unbemanntes Luftfahrzeug wiegt beim Start unter 55 Pfund, alles an Bord eingeschlossen.'),
  'es': ('La Parte 107 cubre los drones que pesan…', ['Menos de 25 kg', 'Menos de 55 lb', 'Menos de 250 g', 'Hasta 150 kg'], 'Un pequeño avión no tripulado pesa menos de 55 libras al despegar, con todo lo que lleva.')}),
 (SA, 'GACAR 107.10(a)(1)', 1, {
  'fr': ('Quelle limite de poids s’applique à la catégorie ouverte du GACAR Part 107 ?', ['Moins de 5 kg', 'Moins de 25 kg', 'Moins de 55 lb', 'Moins de 150 kg'], 'La catégorie ouverte couvre les aéronefs de moins de 25 kg ; de 25 à 150 kg, c’est la catégorie spécifique.'),
  'de': ('Welche Gewichtsgrenze gilt für die offene Kategorie nach GACAR Part 107?', ['Unter 5 kg', 'Unter 25 kg', 'Unter 55 lb', 'Unter 150 kg'], 'Die offene Kategorie gilt für Luftfahrzeuge unter 25 kg; von 25 bis 150 kg ist es die spezielle Kategorie.'),
  'es': ('¿Qué límite de peso tiene la categoría abierta del GACAR Part 107?', ['Menos de 5 kg', 'Menos de 25 kg', 'Menos de 55 lb', 'Menos de 150 kg'], 'La categoría abierta cubre aeronaves de menos de 25 kg; de 25 a 150 kg es la categoría específica.')}),
 (SA, 'GACAR 107.59(b)', 2, {
  'fr': ('Quelle est la hauteur maximale au-dessus du sol en catégorie ouverte ?', ['60 m', '90 m', '120 m (400 ft)', '150 m'], 'Ne volez pas à plus de 120 m (400 ft) au-dessus du sol.'),
  'de': ('Wie hoch darf man in der offenen Kategorie höchstens über Grund fliegen?', ['60 m', '90 m', '120 m (400 ft)', '150 m'], 'Nicht höher als 120 m (400 ft) über Grund fliegen.'),
  'es': ('¿Cuál es la altura máxima sobre el suelo en la categoría abierta?', ['60 m', '90 m', '120 m (400 ft)', '150 m'], 'No vuele a más de 120 m (400 ft) sobre el suelo.')}),
 (SA, 'GACA AC 107-02; GACAR 107.73', 2, {
  'fr': ('Quel score faut-il pour réussir l’examen de pilote à distance de la GACA ?', ['60 %', '70 %', '75 %', '80 %'], 'L’examen compte 60 questions et la note de passage est de 75 %.'),
  'de': ('Welche Punktzahl braucht man, um die Fernpiloten-Prüfung der GACA zu bestehen?', ['60 %', '70 %', '75 %', '80 %'], 'Die Prüfung hat 60 Fragen, bestanden ist sie ab 75 %.'),
  'es': ('¿Qué nota hace falta para aprobar el examen de piloto remoto de la GACA?', ['60 %', '70 %', '75 %', '80 %'], 'El examen tiene 60 preguntas y se aprueba con 75 %.')}),
 (SA, 'GACAR 107.10(a)(3)(iv)', 2, {
  'fr': ('En catégorie ouverte, à quelle distance d’un aéroport contrôlé faut-il rester ?', ['Au moins 2 km', 'Au moins 5 km', 'Au moins 8 km', 'Au moins 15 km'], 'Les vols de catégorie ouverte sont interdits à moins de 8 km d’un aéroport contrôlé.'),
  'de': ('Welchen Abstand muss man in der offenen Kategorie zu einem kontrollierten Flughafen halten?', ['Mindestens 2 km', 'Mindestens 5 km', 'Mindestens 8 km', 'Mindestens 15 km'], 'Flüge der offenen Kategorie sind im Umkreis von 8 km um einen kontrollierten Flughafen verboten.'),
  'es': ('En la categoría abierta, ¿a qué distancia de un aeropuerto controlado hay que estar?', ['Al menos 2 km', 'Al menos 5 km', 'Al menos 8 km', 'Al menos 15 km'], 'Los vuelos de categoría abierta están prohibidos a menos de 8 km de un aeropuerto controlado.')}),
 (SA, 'GACA AC 107-02', 2, {
  'fr': ('Vous avez échoué à l’examen. Quand pouvez-vous le repasser ?', ['Le lendemain', 'Après 7 jours', 'Après 14 jours', 'Après 6 mois'], 'Un nouvel examen est possible après 14 jours, en présentiel.'),
  'de': ('Sie sind durch die Prüfung gefallen. Wann dürfen Sie sie wiederholen?', ['Am nächsten Tag', 'Nach 7 Tagen', 'Nach 14 Tagen', 'Nach 6 Monaten'], 'Eine Wiederholung ist nach 14 Tagen möglich, vor Ort.'),
  'es': ('Suspendió el examen. ¿Cuándo puede repetirlo?', ['Al día siguiente', 'A los 7 días', 'A los 14 días', 'A los 6 meses'], 'Se puede repetir a los 14 días, de forma presencial.')}),
 (SA, 'GACAR 107.65', 2, {
  'fr': ('Quel est l’âge minimum pour le certificat de pilote à distance de la GACA ?', ['16', '17', '18', '21'], 'Il faut avoir au moins 18 ans, passer un contrôle de sécurité et lire et parler l’anglais.'),
  'de': ('Wie alt muss man für das Fernpilotenzeugnis der GACA mindestens sein?', ['16', '17', '18', '21'], 'Mindestens 18 Jahre, eine Sicherheitsprüfung sowie Englisch lesen und sprechen.'),
  'es': ('¿Cuál es la edad mínima para el certificado de piloto remoto de la GACA?', ['16', '17', '18', '21'], 'Hay que tener al menos 18 años, pasar un control de seguridad y leer y hablar inglés.')}),
 (AE, 'GCAA CAR-UAR, UAR.ORG.020(b)(1)', 2, {
  'fr': ('Quel est le poids maximal d’un drone de loisir selon les règles de la GCAA ?', ['250 g', '2 kg', '5 kg', '25 kg'], 'Le vol de loisir concerne les aéronefs sans pilote jusqu’à 5 kg.'),
  'de': ('Wie schwer darf eine Freizeitdrohne nach den GCAA-Regeln höchstens sein?', ['250 g', '2 kg', '5 kg', '25 kg'], 'Freizeitflug gilt für unbemannte Luftfahrzeuge bis 5 kg.'),
  'es': ('¿Cuál es el peso máximo de un dron recreativo según las normas de la GCAA?', ['250 g', '2 kg', '5 kg', '25 kg'], 'El vuelo recreativo es para aeronaves no tripuladas de hasta 5 kg.')}),
 (AE, 'GCAA CAR-UAR, UAR.ORG.005(a)', 1, {
  'fr': ('Où les résidents enregistrent-ils un drone ?', ['À l’aéroport', 'Sur la plateforme UAE Drones avec UAE PASS', 'Dans n’importe quel commissariat', 'L’enregistrement n’est pas nécessaire'], 'L’enregistrement et les autorisations de vol passent par la plateforme UAE Drones, avec connexion UAE PASS.'),
  'de': ('Wo registrieren Einwohner eine Drohne?', ['Am Flughafen', 'Auf der Plattform UAE Drones mit UAE PASS', 'Bei jeder Polizeistation', 'Keine Registrierung nötig'], 'Registrierung und Fluggenehmigungen laufen über die Plattform UAE Drones mit Anmeldung über UAE PASS.'),
  'es': ('¿Dónde registran los residentes un dron?', ['En el aeropuerto', 'En la plataforma UAE Drones con UAE PASS', 'En cualquier comisaría', 'No hace falta registrarlo'], 'El registro y los permisos de vuelo se hacen en la plataforma UAE Drones, entrando con UAE PASS.')}),
 (AE, 'GCAA CAR-UAR, UAR.ORG.020(a)(6)', 1, {
  'fr': ('Quand un drone de loisir peut-il voler ?', ['De jour comme de nuit avec des feux', 'De jour et à vue', 'À tout moment sous 400 ft', 'Seulement la nuit'], 'Les vols de loisir se font de jour uniquement, à vue et dans les zones approuvées.'),
  'de': ('Wann darf eine Freizeitdrohne fliegen?', ['Tag und Nacht mit Lichtern', 'Bei Tageslicht und in Sichtweite', 'Jederzeit unter 400 ft', 'Nur nachts'], 'Freizeitflüge nur bei Tageslicht, in Sichtweite und in genehmigten Zonen.'),
  'es': ('¿Cuándo puede volar un dron recreativo?', ['De día o de noche con luces', 'De día y a la vista', 'En cualquier momento por debajo de 400 ft', 'Solo de noche'], 'Los vuelos recreativos son solo de día, a la vista y en zonas aprobadas.')}),
]

QS = {l: [Q(f'<b>{c[l]}.</b> {t[l][0]}', t[l][1], a, t[l][2], cite) for c, cite, a, t in RAW] for l in LANGS}

BODY = {
'fr': '''<p>Ces questions sont rédigées à partir du texte des règlements, et chaque réponse cite la section exacte : vous apprenez la règle et où elle se trouve. Ce sont des <b>questions d’entraînement, pas les questions officielles</b> ; la FAA et la GACA ne publient pas leurs banques de questions.</p>
<h2>L’examen en bref</h2>
<table><tr><th>Pays</th><th>Examen</th><th>Format</th><th>Réussite</th></tr>
<tr><td>États-Unis (FAA)</td><td>Unmanned Aircraft General – Small (UAG) dans un centre agréé par la FAA</td><td>60 questions, 2 heures ; 14 ans pour l’examen, 16 pour le certificat</td><td>70 %</td></tr>
<tr><td>Arabie saoudite (GACA)</td><td>Examen de pilote à distance ; demande sur uas.gaca.gov.sa</td><td>60 questions en anglais ; 18 ans ; contrôle de sécurité</td><td>75 %</td></tr>
<tr><td>Émirats (GCAA)</td><td>Certificat de formation d’un organisme agréé par la GCAA, puis enregistrement sur UAE Drones</td><td>Fixé par l’organisme de formation</td><td>—</td></tr>
<tr><td>Égypte</td><td>Autorisation du ministère de la Défense d’abord (loi 216 de 2017)</td><td colspan="2">Voir la <a href="/learn/fr/drone-rules-egypt">page Égypte</a></td></tr></table>
<h2>Test d’entraînement : 17 questions</h2><p>Choisissez une réponse pour voir l’explication et la source. Visez 75 %, la note de passage saoudienne.</p>
{{QUIZ:main}}
<h2>Comment préparer la licence de drone</h2>
<ol><li><b>Apprenez les chiffres par cœur :</b> altitude, vitesse, visibilité, distance aux nuages et délais de déclaration reviennent dans toutes les versions de l’examen.</li>
<li><b>Entraînez-vous aux cartes aéronautiques et aux bulletins météo :</b> l’examen américain insiste sur la lecture de l’espace aérien et le décodage des METAR et TAF.</li>
<li><b>Faites des examens complets chronométrés :</b> 60 questions en 2 heures, ce n’est pas un quiz de 10 questions.</li>
<li><b>Lisez les règles du pays où vous volerez :</b> nos pages <a href="/learn/fr/drone-rules-saudi-arabia">Arabie saoudite</a>, <a href="/learn/fr/drone-rules-uae">Émirats</a>, <a href="/learn/fr/drone-rules-egypt">Égypte</a> et <a href="/learn/fr/drone-rules-usa">États-Unis</a>.</li></ol>
{{CTA}}''',
'de': '''<p>Diese Fragen sind aus dem Text der Vorschriften selbst geschrieben, und jede Antwort nennt den genauen Abschnitt: Sie lernen die Regel und wo sie steht. Es sind <b>Übungsfragen, keine offiziellen Prüfungsfragen</b>; FAA und GACA veröffentlichen ihre Fragenkataloge nicht.</p>
<h2>Die Prüfung im Überblick</h2>
<table><tr><th>Land</th><th>Prüfung</th><th>Format</th><th>Bestehensgrenze</th></tr>
<tr><td>USA (FAA)</td><td>Unmanned Aircraft General – Small (UAG) in einem von der FAA zugelassenen Testzentrum</td><td>60 Fragen, 2 Stunden; Prüfung ab 14, Zeugnis ab 16</td><td>70 %</td></tr>
<tr><td>Saudi-Arabien (GACA)</td><td>Fernpiloten-Prüfung; Antrag auf uas.gaca.gov.sa</td><td>60 Fragen auf Englisch; 18 Jahre; Sicherheitsprüfung</td><td>75 %</td></tr>
<tr><td>VAE (GCAA)</td><td>Schulungsnachweis einer von der GCAA anerkannten Schule, dann Registrierung auf UAE Drones</td><td>Von der Schule festgelegt</td><td>—</td></tr>
<tr><td>Ägypten</td><td>Zuerst Genehmigung des Verteidigungsministeriums (Gesetz 216 von 2017)</td><td colspan="2">Siehe die <a href="/learn/de/drone-rules-egypt">Seite zu Ägypten</a></td></tr></table>
<h2>Übungstest: 17 Fragen</h2><p>Wählen Sie eine Antwort, um Erklärung und Quelle zu sehen. Ziel: 75 %, die saudische Bestehensgrenze.</p>
{{QUIZ:main}}
<h2>So lernen Sie für die Drohnenlizenz</h2>
<ol><li><b>Lernen Sie die Zahlen auswendig:</b> Höhe, Geschwindigkeit, Sicht, Wolkenabstand und Meldefristen kommen in jeder Version der Prüfung vor.</li>
<li><b>Üben Sie Luftfahrtkarten und Wetterberichte:</b> die US-Prüfung legt viel Wert auf das Lesen des Luftraums und das Entschlüsseln von METAR und TAF.</li>
<li><b>Machen Sie vollständige Prüfungen auf Zeit:</b> 60 Fragen in 2 Stunden fühlen sich anders an als ein Quiz mit 10 Fragen.</li>
<li><b>Lesen Sie die Regeln des Landes, in dem Sie fliegen:</b> unsere Seiten zu <a href="/learn/de/drone-rules-saudi-arabia">Saudi-Arabien</a>, <a href="/learn/de/drone-rules-uae">den VAE</a>, <a href="/learn/de/drone-rules-egypt">Ägypten</a> und <a href="/learn/de/drone-rules-usa">den USA</a>.</li></ol>
{{CTA}}''',
'es': '''<p>Estas preguntas están escritas a partir del texto de los reglamentos y cada respuesta cita la sección exacta: aprende la regla y dónde está. Son <b>preguntas de práctica, no las del examen oficial</b>; la FAA y la GACA no publican sus bancos de preguntas.</p>
<h2>El examen en resumen</h2>
<table><tr><th>País</th><th>Examen</th><th>Formato</th><th>Aprobado</th></tr>
<tr><td>EE. UU. (FAA)</td><td>Unmanned Aircraft General – Small (UAG) en un centro autorizado por la FAA</td><td>60 preguntas, 2 horas; 14 años para el examen, 16 para el certificado</td><td>70 %</td></tr>
<tr><td>Arabia Saudí (GACA)</td><td>Examen de piloto remoto; solicitud en uas.gaca.gov.sa</td><td>60 preguntas en inglés; 18 años; control de seguridad</td><td>75 %</td></tr>
<tr><td>Emiratos (GCAA)</td><td>Certificado de una escuela acreditada por la GCAA y luego registro en UAE Drones</td><td>Lo fija la escuela</td><td>—</td></tr>
<tr><td>Egipto</td><td>Primero el permiso del Ministerio de Defensa (Ley 216 de 2017)</td><td colspan="2">Vea la <a href="/learn/es/drone-rules-egypt">página de Egipto</a></td></tr></table>
<h2>Test de práctica: 17 preguntas</h2><p>Elija una respuesta para ver la explicación y la fuente. Apunte al 75 %, la nota de aprobado saudí.</p>
{{QUIZ:main}}
<h2>Cómo estudiar para la licencia de dron</h2>
<ol><li><b>Aprenda las cifras de memoria:</b> altitud, velocidad, visibilidad, distancia a las nubes y plazos de aviso salen en todas las versiones del examen.</li>
<li><b>Practique cartas aeronáuticas e informes meteorológicos:</b> el examen de EE. UU. insiste en leer el espacio aéreo y descifrar METAR y TAF.</li>
<li><b>Haga exámenes completos con tiempo:</b> 60 preguntas en 2 horas no se sienten como un quiz de 10.</li>
<li><b>Lea las normas del país donde volará:</b> nuestras páginas de <a href="/learn/es/drone-rules-saudi-arabia">Arabia Saudí</a>, <a href="/learn/es/drone-rules-uae">Emiratos</a>, <a href="/learn/es/drone-rules-egypt">Egipto</a> y <a href="/learn/es/drone-rules-usa">EE. UU.</a></li></ol>
{{CTA}}''',
}

FAQ = {
'fr': [('Ce sont les vraies questions de la FAA ou de la GACA ?', 'Non. Les banques de questions ne sont pas publiques. Ces questions sont rédigées à partir des règlements et citent la section, elles enseignent donc les mêmes règles.'),
       ('Combien de questions compte l’examen Part 107 et quelle est la note de passage ?', 'L’examen UAG de la FAA compte 60 questions en 2 heures, réussite à 70 %.'),
       ('Quelle est la note de passage de l’examen saoudien de la GACA ?', '60 questions en anglais, réussite à 75 %. En cas d’échec, on peut le repasser après 14 jours.')],
'de': [('Sind das die echten Prüfungsfragen der FAA oder GACA?', 'Nein. Die Fragenkataloge sind nicht öffentlich. Diese Fragen sind aus den Vorschriften geschrieben und nennen den Abschnitt, sie lehren also dieselben Regeln.'),
       ('Wie viele Fragen hat die Part-107-Prüfung und ab wann ist sie bestanden?', 'Die UAG-Prüfung der FAA hat 60 Fragen in 2 Stunden; bestanden ab 70 %.'),
       ('Ab wann ist die saudische GACA-Prüfung bestanden?', '60 Fragen auf Englisch, bestanden ab 75 %. Wer durchfällt, kann nach 14 Tagen wiederholen.')],
'es': [('¿Son las preguntas reales de la FAA o de la GACA?', 'No. Los bancos de preguntas no son públicos. Estas preguntas se basan en los reglamentos y citan la sección, así que enseñan las mismas reglas.'),
       ('¿Cuántas preguntas tiene el examen Parte 107 y con cuánto se aprueba?', 'El examen UAG de la FAA tiene 60 preguntas en 2 horas y se aprueba con 70 %.'),
       ('¿Con cuánto se aprueba el examen saudí de la GACA?', '60 preguntas en inglés, aprobado con 75 %. Si suspende, puede repetirlo a los 14 días.')],
}

T = {
 'fr': ('Test gratuit de licence de drone (FAA Part 107, GACA, Émirats)', 'Test d’entraînement licence drone', 'Test gratuit de pilote de drone : 17 questions tirées des règles FAA Part 107, GACA (Arabie saoudite) et GCAA (Émirats), chaque réponse expliquée avec sa section.', 'Test gratuit de licence de drone', 'Part 107 · GACA · GCAA', '17 questions sur les règles demandées à chaque examen de pilote à distance, chacune expliquée avec sa section.'),
 'de': ('Kostenloser Übungstest Drohnenlizenz (FAA Part 107, GACA, VAE)', 'Übungstest Drohnenlizenz', 'Kostenloser Übungstest für Drohnenpiloten: 17 Fragen aus FAA Part 107, GACA (Saudi-Arabien) und GCAA (VAE), jede Antwort mit ihrem Abschnitt erklärt.', 'Kostenloser Übungstest zur Drohnenlizenz', 'Part 107 · GACA · GCAA', '17 Fragen zu den Regeln, die jede Fernpiloten-Prüfung abfragt, jeweils mit Abschnitt erklärt.'),
 'es': ('Test gratis de licencia de dron (FAA Parte 107, GACA, Emiratos)', 'Test de práctica licencia de dron', 'Test gratis para piloto de dron: 17 preguntas de las normas FAA Parte 107, GACA (Arabia Saudí) y GCAA (Emiratos), cada respuesta explicada con su sección.', 'Test gratis de licencia de dron', 'Parte 107 · GACA · GCAA', '17 preguntas sobre las reglas que entran en todo examen de piloto remoto, cada una con su sección.'),
}

PAGES = {'drone-practice-test': {l: dict(title=T[l][0], crumb=T[l][1], desc=T[l][2], h1=T[l][3], eyebrow=T[l][4], lead=T[l][5],
    body=BODY[l], quizzes={'main': QS[l]}, faq=FAQ[l], app='waypoint', checked=D.C, sources=D.SRC, related=D.REL, **{'pass': 0.75}) for l in LANGS}}
