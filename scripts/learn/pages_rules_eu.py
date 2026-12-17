# French, German and Spanish versions of the Gulf, Saudi and US drone rules pages (added 2026-12-17).
# Same facts, dates and sources as the Arabic, English, Urdu and Turkish pages in
# pages_rules_gulf.py, pages_rules_sa.py, pages_rules_tr.py and pages_rules_us.py.
import pages_rules_gulf as G
import pages_rules_sa as S
import pages_rules_us as U
P, table, L = G.P, G.table, G.L

WARN = {
 'fr': '<p class="lp-note"><b>Avis 2026 :</b> depuis mars 2026, plusieurs pays du Golfe ont suspendu ou limité les vols de drones pour des raisons de sécurité, et les décisions changent vite. Vérifiez la situation actuelle auprès de l’autorité compétente avant tout vol.</p>',
 'de': '<p class="lp-note"><b>Hinweis 2026:</b> Seit März 2026 haben mehrere Golfstaaten Drohnenflüge aus Sicherheitsgründen ausgesetzt oder eingeschränkt, und die Entscheidungen ändern sich schnell. Prüfen Sie vor jedem Flug den aktuellen Stand bei der zuständigen Behörde.</p>',
 'es': '<p class="lp-note"><b>Aviso 2026:</b> desde marzo de 2026 varios países del Golfo suspendieron o limitaron el vuelo de drones por motivos de seguridad, y las decisiones cambian rápido. Confirme la situación actual con la autoridad competente antes de cualquier vuelo.</p>',
}

# ---------- Kuwait ----------
KW = {
 'fr': WARN['fr'] + '''<p>Au Koweït, les drones relèvent de l’<b>Autorité publique de l’aviation civile</b>, et depuis mars 2026 le <b>ministère de l’Intérieur</b> interdit le pilotage de drones et la photographie aérienne dans tout le pays.</p>
<h2>Peut-on faire voler un drone au Koweït aujourd’hui ?</h2>
<p>Non. Le 15 septembre 2026, le ministère de l’Intérieur a rappelé que les drones et la photographie aérienne restent <b>interdits dans tout le Koweït jusqu’à nouvel ordre</b> (Kuwait Times).</p>
<h2>Décret-loi n° 89 de 2026</h2>
<ul><li>Il faut l’accord du ministère de l’Intérieur avant d’utiliser un drone.</li>
<li>Aucun drone ne peut être exploité au Koweït sans licence d’exploitation de l’aviation civile.</li>
<li>Faire voler un drone sans licence, ou y aider, est interdit ; les sanctions incluent la prison et l’amende.</li></ul>
<p>Ces points viennent de la déclaration du président de l’aviation civile (KUNA, 13 septembre 2026). Nous n’avons pas pu lire le texte officiel, donc nous ne donnons pas le montant des amendes.</p>
<p>Règlement : KCASR 22, publié le 29/09/2019 et en vigueur depuis le 05/01/2020. Formulaire d’enregistrement 1288, formulaire de renouvellement du certificat d’exploitant 1289.</p>
{{CTA}}''',
 'de': WARN['de'] + '''<p>In Kuwait unterliegen Drohnen der <b>Öffentlichen Behörde für Zivilluftfahrt</b>, und seit März 2026 verbietet das <b>Innenministerium</b> den Drohnenbetrieb und Luftaufnahmen im ganzen Land.</p>
<h2>Darf man in Kuwait derzeit Drohnen fliegen?</h2>
<p>Nein. Am 15. September 2026 bekräftigte das Innenministerium, dass Drohnen und Luftaufnahmen <b>bis auf Weiteres in ganz Kuwait verboten</b> sind (Kuwait Times).</p>
<h2>Gesetzesdekret Nr. 89 von 2026</h2>
<ul><li>Vor dem Einsatz einer Drohne ist die Zustimmung des Innenministeriums nötig.</li>
<li>Ohne Betriebslizenz der Zivilluftfahrt darf in Kuwait keine Drohne betrieben werden.</li>
<li>Eine Drohne ohne Lizenz zu fliegen oder dabei zu helfen ist verboten; die Strafen umfassen Haft und Geldstrafe.</li></ul>
<p>Diese Punkte stammen aus der Erklärung des Leiters der Zivilluftfahrt (KUNA, 13. September 2026). Den amtlichen Text konnten wir nicht lesen, daher nennen wir keine Bußgeldhöhe.</p>
<p>Vorschrift: KCASR 22, veröffentlicht am 29.09.2019, in Kraft seit 05.01.2020. Registrierungsformular 1288, Formular zur Verlängerung des Betreiberzeugnisses 1289.</p>
{{CTA}}''',
 'es': WARN['es'] + '''<p>En Kuwait los drones dependen de la <b>Autoridad Pública de Aviación Civil</b>, y desde marzo de 2026 el <b>Ministerio del Interior</b> prohíbe operar drones y hacer fotografía aérea en todo el país.</p>
<h2>¿Se puede volar un dron en Kuwait ahora?</h2>
<p>No. El 15 de septiembre de 2026 el Ministerio del Interior reiteró que los drones y la fotografía aérea siguen <b>prohibidos en todo Kuwait hasta nuevo aviso</b> (Kuwait Times).</p>
<h2>Decreto-ley n.º 89 de 2026</h2>
<ul><li>Hace falta la aprobación del Ministerio del Interior antes de usar un dron.</li>
<li>Ningún dron puede operarse en Kuwait sin licencia de explotación de aviación civil.</li>
<li>Volar un dron sin licencia, o ayudar a hacerlo, está prohibido; las sanciones incluyen cárcel y multa.</li></ul>
<p>Estos puntos vienen de la declaración del presidente de la aviación civil (KUNA, 13 de septiembre de 2026). No pudimos leer el texto oficial, así que no damos el importe de las multas.</p>
<p>Reglamento: KCASR 22, publicado el 29/09/2019 y vigente desde el 05/01/2020. Formulario de registro 1288 y de renovación del certificado de operador 1289.</p>
{{CTA}}''',
}
KW_FAQ = {
 'fr': [('Les drones sont-ils interdits au Koweït ?', 'Oui, pour l’instant. Le 15 septembre 2026, le ministère de l’Intérieur a indiqué que les drones et la photographie aérienne restent interdits dans tout le pays jusqu’à nouvel ordre.')],
 'de': [('Sind Drohnen in Kuwait verboten?', 'Ja, derzeit. Am 15. September 2026 erklärte das Innenministerium, dass Drohnen und Luftaufnahmen bis auf Weiteres im ganzen Land verboten bleiben.')],
 'es': [('¿Están prohibidos los drones en Kuwait?', 'Sí, por ahora. El 15 de septiembre de 2026 el Ministerio del Interior dijo que los drones y la fotografía aérea siguen prohibidos en todo el país hasta nuevo aviso.')],
}

# ---------- Qatar ----------
QA = {
 'fr': WARN['fr'] + '''<p>Au Qatar, les drones relèvent de l’<b>Autorité de l’aviation civile (QCAA)</b>, et la <b>loi n° 10 de 2026</b> sur les drones a été publiée sur le site de la QCAA le 20 juillet 2026.</p>
<h2>Peut-on faire voler un drone au Qatar aujourd’hui ?</h2>
<p>Le ministère de l’Intérieur a interdit les drones dans tout le pays en mars 2026. Selon Reuters, il a annoncé le 30 septembre 2026 qu’il les autoriserait <b>dans des zones désignées et à des horaires fixés</b>. Renseignez-vous auprès de l’autorité avant de voler.</p>
<h2>Exigences de la QCAA</h2>
<ul><li>Enregistrement de chaque drone, puis licence et autorisation avant le vol.</li>
<li>L’exploitant doit avoir au moins 18 ans.</li>
<li>5 drones au maximum par entité ; aucun accessoire ajouté.</li>
<li>Assurance avant le vol. La demande se fait sur le portail RPAS de la QCAA.</li></ul>
{{CTA}}''',
 'de': WARN['de'] + '''<p>In Katar unterliegen Drohnen der <b>Zivilluftfahrtbehörde (QCAA)</b>, und 2026 erschien das <b>Gesetz Nr. 10 von 2026</b> über Drohnen (am 20. Juli 2026 auf der Website der QCAA veröffentlicht).</p>
<h2>Darf man in Katar derzeit Drohnen fliegen?</h2>
<p>Das Innenministerium verbot Drohnen im März 2026 landesweit. Laut Reuters kündigte es am 30. September 2026 an, sie <b>in ausgewiesenen Gebieten und zu festgelegten Zeiten</b> zu erlauben. Fragen Sie vor dem Flug bei der Behörde nach.</p>
<h2>Anforderungen der QCAA</h2>
<ul><li>Registrierung jeder Drohne, dann Lizenz und Genehmigung vor dem Flug.</li>
<li>Der Betreiber muss mindestens 18 Jahre alt sein.</li>
<li>Höchstens 5 Drohnen pro Organisation; keine Anbauteile.</li>
<li>Versicherung vor dem Flug. Der Antrag läuft über das RPAS-Portal der QCAA.</li></ul>
{{CTA}}''',
 'es': WARN['es'] + '''<p>En Catar los drones dependen de la <b>Autoridad de Aviación Civil (QCAA)</b>, y en 2026 se publicó la <b>Ley n.º 10 de 2026</b> sobre drones (en el sitio de la QCAA el 20 de julio de 2026).</p>
<h2>¿Se puede volar un dron en Catar ahora?</h2>
<p>El Ministerio del Interior prohibió los drones en todo el país en marzo de 2026. Según Reuters, anunció el 30 de septiembre de 2026 que los permitiría <b>en zonas designadas y en horarios fijados</b>. Consulte a la autoridad antes de volar.</p>
<h2>Requisitos de la QCAA</h2>
<ul><li>Registro de cada dron, y licencia y permiso antes del vuelo.</li>
<li>El operador debe tener al menos 18 años.</li>
<li>Máximo 5 drones por entidad; sin accesorios añadidos.</li>
<li>Seguro antes del vuelo. La solicitud se hace en el portal RPAS de la QCAA.</li></ul>
{{CTA}}''',
}
QA_FAQ = {
 'fr': [('Peut-on faire voler un drone au Qatar ?', 'Les drones ont été interdits en mars 2026 ; en septembre 2026, le ministère de l’Intérieur a annoncé leur autorisation dans des zones et à des horaires fixés. La loi n° 10 de 2026 exige enregistrement et licence avant le vol.')],
 'de': [('Darf man in Katar Drohnen fliegen?', 'Im März 2026 wurden Drohnen verboten; im September 2026 kündigte das Innenministerium Flüge in ausgewiesenen Gebieten zu festen Zeiten an. Gesetz Nr. 10 von 2026 verlangt vor dem Flug Registrierung und Lizenz.')],
 'es': [('¿Se puede volar un dron en Catar?', 'Se prohibieron en marzo de 2026; en septiembre de 2026 el Ministerio del Interior anunció que se permitirían en zonas y horarios fijados. La Ley n.º 10 de 2026 exige registro y licencia antes de volar.')],
}

# ---------- Bahrain ----------
BH = {
 'fr': '''<p>À Bahreïn, l’aviation civile dépend du <b>ministère des Transports et des Télécommunications</b>. Les règles sur les drones sont la directive 1/17 « Exploitation des aéronefs sans pilote (UAV) » et le règlement CAR006.</p>
<h2>Peut-on faire voler un drone à Bahreïn aujourd’hui ?</h2>
<p><b>Non.</b> Selon la page du ministère, <b>toutes les activités et autorisations de drones à Bahreïn sont suspendues jusqu’à nouvel ordre</b>, y compris le vol et les demandes de permis.</p>
{{CTA}}''',
 'de': '''<p>In Bahrain gehört die Zivilluftfahrt zum <b>Ministerium für Verkehr und Telekommunikation</b>. Die Drohnenregeln sind die Richtlinie 1/17 „Betrieb unbemannter Luftfahrzeuge (UAV)“ und die Vorschrift CAR006.</p>
<h2>Darf man in Bahrain derzeit Drohnen fliegen?</h2>
<p><b>Nein.</b> Laut der Seite des Ministeriums sind <b>alle Drohnenaktivitäten und Genehmigungen in Bahrain bis auf Weiteres ausgesetzt</b>, einschließlich Flügen und Anträgen.</p>
{{CTA}}''',
 'es': '''<p>En Baréin la aviación civil depende del <b>Ministerio de Transporte y Telecomunicaciones</b>. Las normas sobre drones son la directiva 1/17 «Operación de vehículos aéreos no tripulados (UAV)» y el reglamento CAR006.</p>
<h2>¿Se puede volar un dron en Baréin ahora?</h2>
<p><b>No.</b> Según la página del ministerio, <b>todas las actividades y aprobaciones de drones en Baréin están suspendidas hasta nuevo aviso</b>, incluidos los vuelos y las solicitudes de permiso.</p>
{{CTA}}''',
}
BH_FAQ = {
 'fr': [('Les drones sont-ils autorisés à Bahreïn ?', 'Pas pour le moment. Toutes les activités et autorisations sont suspendues jusqu’à nouvel ordre.')],
 'de': [('Sind Drohnen in Bahrain erlaubt?', 'Derzeit nicht. Alle Aktivitäten und Genehmigungen sind bis auf Weiteres ausgesetzt.')],
 'es': [('¿Están permitidos los drones en Baréin?', 'Por ahora no. Todas las actividades y aprobaciones están suspendidas hasta nuevo aviso.')],
}

# ---------- Oman ----------
OM = {
 'fr': WARN['fr'] + '''<p>À Oman, les drones relèvent de l’<b>Autorité de l’aviation civile</b>. Le 25 mai 2026, elle a <b>repris la délivrance des permis</b> de drones à usage public, commercial et de loisir ; le vol n’est autorisé <b>que dans les zones vertes affichées sur la plateforme « Serb »</b> (Times of Oman).</p>
<h2>Conditions principales</h2>
<ul><li>L’exploitant doit avoir au moins 18 ans ; la demande se fait avec le formulaire AWR 033 et les frais sont payés avant l’accord.</li>
<li>La police, la sécurité intérieure et l’armée de l’air ne doivent pas s’y opposer ; il faut aussi l’accord du ministère de l’Information pour filmer.</li>
<li>Modèles réduits de loisir (CAR-101) : jusqu’à 400 ft, à vue, jamais de nuit, à au moins 5,5 km d’un aéroport.</li></ul>
{{CTA}}''',
 'de': WARN['de'] + '''<p>In Oman unterliegen Drohnen der <b>Zivilluftfahrtbehörde</b>. Am 25. Mai 2026 hat sie die Drohnengenehmigungen für staatliche, gewerbliche und private Nutzung <b>wieder aufgenommen</b>; geflogen werden darf <b>nur in den grünen Zonen der Plattform „Serb“</b> (Times of Oman).</p>
<h2>Wichtigste Voraussetzungen</h2>
<ul><li>Der Betreiber muss mindestens 18 Jahre alt sein; der Antrag läuft über das Formular AWR 033, die Gebühr wird vor der Genehmigung bezahlt.</li>
<li>Polizei, innere Sicherheit und Luftwaffe dürfen keine Einwände haben; für Aufnahmen braucht es auch die Zustimmung des Informationsministeriums.</li>
<li>Freizeit-Modellflugzeuge (CAR-101): bis 400 ft, in Sichtweite, nie nachts, mindestens 5,5 km vom Flughafen entfernt.</li></ul>
{{CTA}}''',
 'es': WARN['es'] + '''<p>En Omán los drones dependen de la <b>Autoridad de Aviación Civil</b>. El 25 de mayo de 2026 <b>reanudó los permisos</b> de drones para uso público, comercial y recreativo; solo se puede volar <b>en las zonas verdes que muestra la plataforma «Serb»</b> (Times of Oman).</p>
<h2>Requisitos principales</h2>
<ul><li>El operador debe tener al menos 18 años; la solicitud se hace con el formulario AWR 033 y la tasa se paga antes de la aprobación.</li>
<li>La policía, la seguridad interior y la fuerza aérea no deben oponerse; para grabar también hace falta la aprobación del Ministerio de Información.</li>
<li>Aeromodelos recreativos (CAR-101): hasta 400 ft, a la vista, nunca de noche, a al menos 5,5 km de un aeropuerto.</li></ul>
{{CTA}}''',
}
OM_FAQ = {
 'fr': [('Les drones sont-ils autorisés à Oman ?', 'Oui, avec un permis et uniquement dans les zones vertes de la plateforme Serb (depuis le 25 mai 2026).')],
 'de': [('Sind Drohnen in Oman erlaubt?', 'Ja, mit Genehmigung und nur in den grünen Zonen der Plattform Serb (seit 25. Mai 2026).')],
 'es': [('¿Están permitidos los drones en Omán?', 'Sí, con permiso y solo en las zonas verdes de la plataforma Serb (desde el 25 de mayo de 2026).')],
}

# ---------- Gulf comparison ----------
def _regs(lang):
    return {
     'fr': ['GACA', 'GCAA', 'Aviation civile + ministère de l’Intérieur', 'QCAA + ministère de l’Intérieur', 'Ministère des Transports', 'Autorité de l’aviation civile', 'Ministère de la Défense', 'FAA'],
     'de': ['GACA', 'GCAA', 'Zivilluftfahrt + Innenministerium', 'QCAA + Innenministerium', 'Verkehrsministerium', 'Zivilluftfahrtbehörde', 'Verteidigungsministerium', 'FAA'],
     'es': ['GACA', 'GCAA', 'Aviación civil + Ministerio del Interior', 'QCAA + Ministerio del Interior', 'Ministerio de Transporte', 'Autoridad de Aviación Civil', 'Ministerio de Defensa', 'FAA'],
    }[lang]

GL_TXT = {
 'fr': ('Comparaison rapide des règles sur les drones dans les pays du Golfe, en Égypte et aux États-Unis. Cliquez sur un pays pour le détail.',
        ['Pays', 'Autorité', 'Situation en décembre 2026'],
        ['Arabie saoudite', 'Émirats arabes unis', 'Koweït', 'Qatar', 'Bahreïn', 'Oman', 'Égypte', 'États-Unis'],
        ['Autorisé avec enregistrement et permis', 'Suspendu temporairement (décision de sécurité 2026-03)', 'Interdit jusqu’à nouvel ordre', 'Autorisé dans des zones et horaires fixés', 'Suspendu jusqu’à nouvel ordre', 'Permis délivrés de nouveau depuis le 25 mai 2026', 'Interdit sans autorisation préalable', 'Autorisé (TRUST pour le loisir, Part 107 pour le travail)']),
 'de': ('Kurzer Vergleich der Drohnenregeln in den Golfstaaten, Ägypten und den USA. Klicken Sie auf ein Land für Details.',
        ['Land', 'Behörde', 'Stand Dezember 2026'],
        ['Saudi-Arabien', 'VAE', 'Kuwait', 'Katar', 'Bahrain', 'Oman', 'Ägypten', 'USA'],
        ['Erlaubt mit Registrierung und Genehmigung', 'Vorübergehend ausgesetzt (Sicherheitsentscheidung 2026-03)', 'Verboten bis auf Weiteres', 'Erlaubt in ausgewiesenen Gebieten und Zeiten', 'Ausgesetzt bis auf Weiteres', 'Genehmigungen seit 25. Mai 2026 wieder erteilt', 'Ohne vorherige Genehmigung verboten', 'Erlaubt (TRUST für Hobby, Part 107 für Arbeit)']),
 'es': ('Comparación rápida de las normas de drones en los países del Golfo, Egipto y EE. UU. Haga clic en un país para ver el detalle.',
        ['País', 'Autoridad', 'Situación en diciembre de 2026'],
        ['Arabia Saudí', 'Emiratos Árabes Unidos', 'Kuwait', 'Catar', 'Baréin', 'Omán', 'Egipto', 'EE. UU.'],
        ['Permitido con registro y permiso', 'Suspendido temporalmente (decisión de seguridad 2026-03)', 'Prohibido hasta nuevo aviso', 'Permitido en zonas y horarios fijados', 'Suspendido hasta nuevo aviso', 'Permisos de nuevo desde el 25 de mayo de 2026', 'Prohibido sin permiso previo', 'Permitido (TRUST para ocio, Parte 107 para trabajo)']),
}

def gl_body(lang):
    intro, head, names, states = GL_TXT[lang]
    slugs = ['drone-rules-saudi-arabia', 'drone-rules-uae', 'drone-rules-kuwait', 'drone-rules-qatar', 'drone-rules-bahrain', 'drone-rules-oman', 'drone-rules-egypt', 'drone-rules-usa']
    rows = [[L(lang, s, n), r, st] for s, n, r, st in zip(slugs, names, _regs(lang), states)]
    return WARN[lang] + f'<p>{intro}</p>' + table(head, rows) + '{{CTA}}'

GL_FAQ = {
 'fr': [('Où peut-on faire voler un drone dans le Golfe aujourd’hui ?', 'En décembre 2026 : en Arabie saoudite (avec enregistrement et permis), à Oman (zones vertes de Serb) et au Qatar (zones et horaires fixés). Vérifiez auprès de l’autorité avant de voler.')],
 'de': [('Wo am Golf darf man derzeit Drohnen fliegen?', 'Stand Dezember 2026: Saudi-Arabien (mit Registrierung und Genehmigung), Oman (grüne Zonen von Serb) und Katar (ausgewiesene Gebiete und Zeiten). Klären Sie das vor dem Flug mit der Behörde.')],
 'es': [('¿Dónde se puede volar un dron en el Golfo ahora?', 'En diciembre de 2026: Arabia Saudí (con registro y permiso), Omán (zonas verdes de Serb) y Catar (zonas y horarios fijados). Confírmelo con la autoridad antes de volar.')],
}

# ---------- Saudi Arabia ----------
SA = {
 'fr': '''<p>En Arabie saoudite, les règles sur les drones sont fixées par l’<b>Autorité générale de l’aviation civile (GACA)</b> dans le GACAR Part 107. Voici les points clés, avec le numéro de section.</p>
<h2>Règles principales de la catégorie ouverte</h2>
<ul><li><b>Poids :</b> moins de 25 kg <cite>(107.10)</cite> ; de 25 à 150 kg, catégorie spécifique.</li>
<li><b>Hauteur :</b> 120 m (400 ft) au-dessus du sol au maximum <cite>(107.59(b))</cite>.</li>
<li><b>Vue :</b> le drone reste à vue pendant tout le vol <cite>(107.37)</cite>.</li>
<li><b>Nuit :</b> vol de nuit interdit en catégorie ouverte <cite>(107.35)</cite>.</li>
<li><b>Aéroports :</b> interdit à moins de 8 km d’un aéroport contrôlé <cite>(107.10)</cite>.</li>
<li><b>Personnes :</b> à 30 m des personnes non concernées, jamais au-dessus d’une foule <cite>(107.10)</cite>.</li>
<li><b>Photo et cartographie :</b> accord préalable obligatoire <cite>(107.8)</cite>.</li>
<li><b>Remote ID :</b> obligatoire depuis le 1er janvier 2026 <cite>(107.302)</cite>.</li></ul>
<h2>Enregistrement</h2><p>L’enregistrement du drone <cite>(107.15)</cite> et l’autorisation d’exploitation <cite>(107.17)</cite> se font sur la plateforme uas.gaca.gov.sa de la GACA.</p>
<h2>Comment obtenir la licence de drone saoudienne ?</h2>
<ol><li>18 ans, accord de sécurité, lecture et expression orale en anglais <cite>(107.65)</cite>.</li>
<li>Demande sur uas.gaca.gov.sa, puis contrôle de sécurité.</li>
<li>Examen en anglais de 60 questions, réussite à 75 % <cite>(107.73)</cite>.</li>
<li>En cas d’échec, nouvel examen en présentiel après 14 jours.</li>
<li>Mise à jour des connaissances tous les 24 mois <cite>(107.71)</cite>.</li></ol>
{{CTA}}''',
 'de': '''<p>In Saudi-Arabien legt die <b>Allgemeine Behörde für Zivilluftfahrt (GACA)</b> die Drohnenregeln im GACAR Part 107 fest. Hier die wichtigsten Punkte mit Abschnittsnummer.</p>
<h2>Wichtigste Regeln der offenen Kategorie</h2>
<ul><li><b>Gewicht:</b> unter 25 kg <cite>(107.10)</cite>; 25 bis 150 kg spezielle Kategorie.</li>
<li><b>Höhe:</b> höchstens 120 m (400 ft) über Grund <cite>(107.59(b))</cite>.</li>
<li><b>Sicht:</b> die Drohne bleibt während des ganzen Flugs in Sichtweite <cite>(107.37)</cite>.</li>
<li><b>Nacht:</b> Nachtflüge in der offenen Kategorie verboten <cite>(107.35)</cite>.</li>
<li><b>Flughäfen:</b> verboten im Umkreis von 8 km um einen kontrollierten Flughafen <cite>(107.10)</cite>.</li>
<li><b>Menschen:</b> 30 m Abstand zu Unbeteiligten, nie über Menschenmengen <cite>(107.10)</cite>.</li>
<li><b>Foto und Kartierung:</b> vorherige Genehmigung nötig <cite>(107.8)</cite>.</li>
<li><b>Remote ID:</b> seit 1. Januar 2026 Pflicht <cite>(107.302)</cite>.</li></ul>
<h2>Registrierung</h2><p>Die Registrierung der Drohne <cite>(107.15)</cite> und die Betriebsgenehmigung <cite>(107.17)</cite> laufen über die GACA-Plattform uas.gaca.gov.sa.</p>
<h2>Wie bekommt man die saudische Drohnenlizenz?</h2>
<ol><li>18 Jahre, Sicherheitsfreigabe, Englisch lesen und sprechen <cite>(107.65)</cite>.</li>
<li>Antrag auf uas.gaca.gov.sa, danach Sicherheitsprüfung.</li>
<li>Prüfung auf Englisch mit 60 Fragen, bestanden ab 75 % <cite>(107.73)</cite>.</li>
<li>Bei Nichtbestehen nach 14 Tagen erneute Prüfung vor Ort.</li>
<li>Wissensauffrischung alle 24 Monate <cite>(107.71)</cite>.</li></ol>
{{CTA}}''',
 'es': '''<p>En Arabia Saudí las normas de drones las fija la <b>Autoridad General de Aviación Civil (GACA)</b> en el GACAR Part 107. Estos son los puntos clave, con el número de sección.</p>
<h2>Reglas principales de la categoría abierta</h2>
<ul><li><b>Peso:</b> menos de 25 kg <cite>(107.10)</cite>; de 25 a 150 kg, categoría específica.</li>
<li><b>Altura:</b> máximo 120 m (400 ft) sobre el suelo <cite>(107.59(b))</cite>.</li>
<li><b>Visión:</b> el dron debe estar a la vista durante todo el vuelo <cite>(107.37)</cite>.</li>
<li><b>Noche:</b> vuelo nocturno prohibido en la categoría abierta <cite>(107.35)</cite>.</li>
<li><b>Aeropuertos:</b> prohibido a menos de 8 km de un aeropuerto controlado <cite>(107.10)</cite>.</li>
<li><b>Personas:</b> a 30 m de personas ajenas, nunca sobre multitudes <cite>(107.10)</cite>.</li>
<li><b>Fotografía y cartografía:</b> requieren aprobación previa <cite>(107.8)</cite>.</li>
<li><b>Remote ID:</b> obligatorio desde el 1 de enero de 2026 <cite>(107.302)</cite>.</li></ul>
<h2>Registro</h2><p>El registro del dron <cite>(107.15)</cite> y el permiso de operación <cite>(107.17)</cite> se hacen en la plataforma uas.gaca.gov.sa de la GACA.</p>
<h2>¿Cómo obtener la licencia de dron saudí?</h2>
<ol><li>18 años, autorización de seguridad, leer y hablar inglés <cite>(107.65)</cite>.</li>
<li>Solicitud en uas.gaca.gov.sa y luego control de seguridad.</li>
<li>Examen en inglés de 60 preguntas, aprobado con 75 % <cite>(107.73)</cite>.</li>
<li>Si suspende, nuevo examen presencial tras 14 días.</li>
<li>Actualización de conocimientos cada 24 meses <cite>(107.71)</cite>.</li></ol>
{{CTA}}''',
}
SA_FAQ = {
 'fr': [('Faut-il une licence pour faire voler un drone en Arabie saoudite ?', 'Oui : l’enregistrement du drone et l’autorisation d’exploitation se font sur uas.gaca.gov.sa, et le pilote obtient le certificat de pilote à distance de la GACA après l’examen.'),
        ('En quelle langue est l’examen saoudien ?', 'En anglais ; 60 questions, réussite à 75 %.')],
 'de': [('Braucht man in Saudi-Arabien eine Drohnenlizenz?', 'Ja: Registrierung und Betriebsgenehmigung laufen über uas.gaca.gov.sa, und der Pilot erhält nach der Prüfung das Fernpilotenzeugnis der GACA.'),
        ('In welcher Sprache ist die saudische Prüfung?', 'Auf Englisch; 60 Fragen, bestanden ab 75 %.')],
 'es': [('¿Hace falta licencia para volar un dron en Arabia Saudí?', 'Sí: el registro del dron y el permiso de operación se hacen en uas.gaca.gov.sa, y el piloto recibe el certificado de piloto remoto de la GACA tras aprobar el examen.'),
        ('¿En qué idioma es el examen saudí?', 'En inglés; 60 preguntas, aprobado con 75 %.')],
}

# ---------- USA (fr, de; es already in pages_rules_us.py) ----------
US = {
 'fr': '''<p>Aux États-Unis, la <b>FAA</b> prévoit deux voies : voler pour le loisir sous l’exception récréative, ou voler pour tout autre usage (travail rémunéré, immobilier, topographie, inspection) sous la <b>Part 107</b> avec un certificat de pilote à distance.</p>
<h2>Vol de loisir</h2>
<ul><li>Réussir <b>TRUST</b>, le test de sécurité gratuit, et garder l’attestation.</li>
<li><b>Enregistrer</b> sur FAA DroneZone les drones de 250 g (0,55 lb) ou plus et y inscrire le numéro.</li>
<li>Ne pas dépasser <b>400 ft</b> en espace non contrôlé (classe G) ; l’espace contrôlé exige une autorisation via LAANC ou DroneZone.</li>
<li>Les drones enregistrés doivent avoir le <b>Remote ID</b>, sauf dans une zone reconnue par la FAA (FRIA).</li></ul>
<h2>Règles de la Part 107</h2>
<table><tr><th>Règle</th><th>Limite</th></tr>
<tr><td>Poids</td><td>Moins de 55 lb <cite>(107.3)</cite></td></tr>
<tr><td>Altitude</td><td>400 ft au-dessus du sol <cite>(107.51(b))</cite></td></tr>
<tr><td>Vitesse</td><td>87 nœuds (100 mph) <cite>(107.51(a))</cite></td></tr>
<tr><td>Visibilité</td><td>3 miles terrestres <cite>(107.51(c))</cite></td></tr>
<tr><td>Nuages</td><td>500 ft en dessous et 2 000 ft à l’horizontale <cite>(107.51(d))</cite></td></tr>
<tr><td>Nuit</td><td>Feux anticollision visibles à 3 miles <cite>(107.29)</cite></td></tr>
<tr><td>Accidents</td><td>Déclaration sous 10 jours en cas de blessure grave ou de dégâts de plus de 500 USD <cite>(107.9)</cite></td></tr></table>
<h2>Comment obtenir la licence de drone Part 107</h2>
<ol><li>Avoir 16 ans pour le certificat <cite>(107.61)</cite> ; l’examen est possible dès 14 ans.</li>
<li>Obtenir un FTN dans IACRA.</li>
<li>Réserver l’examen <b>UAG</b> dans un centre agréé par la FAA : 60 questions, 2 heures, réussite à 70 %. L’examen est en anglais.</li>
<li>Remplir le formulaire 8710-13 dans IACRA ; après le contrôle de la TSA, vous recevez le certificat.</li>
<li>Formation périodique gratuite en ligne tous les 24 mois <cite>(107.65)</cite> ; en cas d’échec, attendre 14 jours avant de repasser <cite>(107.71)</cite>.</li></ol>
{{CTA}}''',
 'de': '''<p>In den USA kennt die <b>FAA</b> zwei Wege: zum Spaß fliegen unter der Freizeitausnahme oder für jeden anderen Zweck (bezahlte Arbeit, Immobilien, Vermessung, Inspektion) unter <b>Part 107</b> mit einem Fernpilotenzeugnis.</p>
<h2>Freizeitflug</h2>
<ul><li><b>TRUST</b> bestehen, den kostenlosen Sicherheitstest, und den Nachweis mitführen.</li>
<li>Drohnen ab 250 g (0,55 lb) in FAA DroneZone <b>registrieren</b> und die Nummer anbringen.</li>
<li>Höchstens <b>400 ft</b> im unkontrollierten Luftraum (Klasse G); kontrollierter Luftraum braucht eine Freigabe über LAANC oder DroneZone.</li>
<li>Registrierte Drohnen brauchen <b>Remote ID</b>, außer in einem von der FAA anerkannten Gebiet (FRIA).</li></ul>
<h2>Regeln nach Part 107</h2>
<table><tr><th>Regel</th><th>Grenze</th></tr>
<tr><td>Gewicht</td><td>Unter 55 lb <cite>(107.3)</cite></td></tr>
<tr><td>Höhe</td><td>400 ft über Grund <cite>(107.51(b))</cite></td></tr>
<tr><td>Geschwindigkeit</td><td>87 Knoten (100 mph) <cite>(107.51(a))</cite></td></tr>
<tr><td>Sicht</td><td>3 Meilen <cite>(107.51(c))</cite></td></tr>
<tr><td>Wolken</td><td>500 ft darunter und 2.000 ft horizontal <cite>(107.51(d))</cite></td></tr>
<tr><td>Nacht</td><td>Antikollisionslichter, sichtbar auf 3 Meilen <cite>(107.29)</cite></td></tr>
<tr><td>Unfälle</td><td>Meldung binnen 10 Tagen bei schwerer Verletzung oder Schaden über 500 USD <cite>(107.9)</cite></td></tr></table>
<h2>So bekommen Sie die Drohnenlizenz nach Part 107</h2>
<ol><li>Für das Zeugnis 16 Jahre alt sein <cite>(107.61)</cite>; die Prüfung ist ab 14 möglich.</li>
<li>Eine FTN in IACRA anlegen.</li>
<li>Die <b>UAG</b>-Prüfung in einem von der FAA zugelassenen Zentrum buchen: 60 Fragen, 2 Stunden, bestanden ab 70 %. Die Prüfung ist auf Englisch.</li>
<li>Formular 8710-13 in IACRA ausfüllen; nach der TSA-Prüfung erhalten Sie das Zeugnis.</li>
<li>Kostenlose Online-Wiederholungsschulung alle 24 Monate <cite>(107.65)</cite>; nach Nichtbestehen 14 Tage bis zur Wiederholung warten <cite>(107.71)</cite>.</li></ol>
{{CTA}}''',
}
US_FAQ = {
 'fr': [('Faut-il une licence pour faire voler un drone aux États-Unis ?', 'Pour le loisir, il faut l’attestation gratuite TRUST et l’enregistrement des drones de 250 g ou plus. Pour tout autre usage, il faut le certificat de pilote à distance Part 107.'),
        ('Combien de questions compte l’examen Part 107 ?', '60 questions en 2 heures, réussite à 70 %, et l’examen est en anglais.')],
 'de': [('Braucht man in den USA eine Drohnenlizenz?', 'Für die Freizeit reichen das kostenlose TRUST-Zertifikat und die Registrierung von Drohnen ab 250 g. Für jeden anderen Zweck braucht man das Fernpilotenzeugnis nach Part 107.'),
        ('Wie viele Fragen hat die Part-107-Prüfung?', '60 Fragen in 2 Stunden, bestanden ab 70 %, und die Prüfung ist auf Englisch.')],
}

T = {
 'drone-rules-kuwait': {
  'fr': ('Règles des drones au Koweït 2026 : le vol est-il autorisé ?', 'Règles des drones au Koweït', 'Les drones sont-ils interdits au Koweït ? L’interdiction nationale du ministère de l’Intérieur et les exigences du décret-loi n° 89 de 2026.', 'Règles des drones au Koweït en 2026', 'Aviation civile · ministère de l’Intérieur', 'L’interdiction actuelle et les exigences de la nouvelle loi.'),
  'de': ('Drohnenregeln in Kuwait 2026: Ist Fliegen erlaubt?', 'Drohnenregeln in Kuwait', 'Sind Drohnen in Kuwait verboten? Das landesweite Verbot des Innenministeriums und die Vorgaben des Gesetzesdekrets Nr. 89 von 2026.', 'Drohnenregeln in Kuwait 2026', 'Zivilluftfahrt · Innenministerium', 'Das aktuelle Verbot und die Vorgaben des neuen Gesetzes.'),
  'es': ('Normas de drones en Kuwait 2026: ¿se puede volar?', 'Normas de drones en Kuwait', '¿Están prohibidos los drones en Kuwait? La prohibición nacional del Ministerio del Interior y los requisitos del decreto-ley n.º 89 de 2026.', 'Normas de drones en Kuwait en 2026', 'Aviación civil · Ministerio del Interior', 'La prohibición actual y los requisitos de la nueva ley.')},
 'drone-rules-qatar': {
  'fr': ('Règles des drones au Qatar 2026 : loi n° 10 et enregistrement', 'Règles des drones au Qatar', 'Règles des drones au Qatar : loi n° 10 de 2026, enregistrement et licence QCAA, âge minimum de 18 ans et vols autorisés dans des zones désignées.', 'Règles des drones au Qatar en 2026', 'QCAA · Qatar', 'La situation actuelle et la démarche.'),
  'de': ('Drohnenregeln in Katar 2026: Gesetz Nr. 10 und Registrierung', 'Drohnenregeln in Katar', 'Drohnenregeln in Katar: Gesetz Nr. 10 von 2026, Registrierung und Lizenz bei der QCAA, Mindestalter 18 und Flüge in ausgewiesenen Gebieten.', 'Drohnenregeln in Katar 2026', 'QCAA · Katar', 'Aktueller Stand und Antragsweg.'),
  'es': ('Normas de drones en Catar 2026: Ley n.º 10 y registro', 'Normas de drones en Catar', 'Normas de drones en Catar: Ley n.º 10 de 2026, registro y licencia de la QCAA, edad mínima de 18 años y vuelos en zonas designadas.', 'Normas de drones en Catar en 2026', 'QCAA · Catar', 'Situación actual y cómo solicitarlo.')},
 'drone-rules-bahrain': {
  'fr': ('Règles des drones à Bahreïn 2026 : les drones sont-ils autorisés ?', 'Règles des drones à Bahreïn', 'Les drones sont-ils autorisés à Bahreïn ? Selon le ministère des Transports, toutes les activités et autorisations sont suspendues jusqu’à nouvel ordre.', 'Règles des drones à Bahreïn en 2026', 'Ministère des Transports', 'La situation actuelle selon la page du ministère.'),
  'de': ('Drohnenregeln in Bahrain 2026: Sind Drohnen erlaubt?', 'Drohnenregeln in Bahrain', 'Sind Drohnen in Bahrain erlaubt? Laut Verkehrsministerium sind alle Drohnenaktivitäten und Genehmigungen bis auf Weiteres ausgesetzt.', 'Drohnenregeln in Bahrain 2026', 'Verkehrsministerium', 'Der aktuelle Stand laut der Seite des Ministeriums.'),
  'es': ('Normas de drones en Baréin 2026: ¿están permitidos?', 'Normas de drones en Baréin', '¿Están permitidos los drones en Baréin? Según el Ministerio de Transporte, todas las actividades y aprobaciones están suspendidas hasta nuevo aviso.', 'Normas de drones en Baréin en 2026', 'Ministerio de Transporte', 'La situación actual según la página del ministerio.')},
 'drone-rules-oman': {
  'fr': ('Règles des drones à Oman 2026 : permis et plateforme Serb', 'Règles des drones à Oman', 'Règles des drones à Oman : les permis sont de nouveau délivrés depuis le 25 mai 2026, et le vol n’est autorisé que dans les zones vertes de la plateforme Serb.', 'Règles des drones à Oman en 2026', 'Autorité de l’aviation civile · Oman', 'Permis et conditions.'),
  'de': ('Drohnenregeln in Oman 2026: Genehmigung und Serb-Plattform', 'Drohnenregeln in Oman', 'Drohnenregeln in Oman: Seit 25. Mai 2026 werden wieder Genehmigungen erteilt; geflogen werden darf nur in den grünen Zonen der Plattform Serb.', 'Drohnenregeln in Oman 2026', 'Zivilluftfahrtbehörde · Oman', 'Genehmigungen und Voraussetzungen.'),
  'es': ('Normas de drones en Omán 2026: permisos y plataforma Serb', 'Normas de drones en Omán', 'Normas de drones en Omán: los permisos se conceden de nuevo desde el 25 de mayo de 2026 y solo se vuela en las zonas verdes de la plataforma Serb.', 'Normas de drones en Omán en 2026', 'Autoridad de Aviación Civil · Omán', 'Permisos y requisitos.')},
 'drone-rules-gulf': {
  'fr': ('Règles des drones dans le Golfe 2026 : comparatif des pays', 'Règles des drones dans le Golfe', 'Règles des drones en Arabie saoudite, aux Émirats, au Koweït, au Qatar, à Bahreïn, à Oman, en Égypte et aux États-Unis en un tableau : autorité et situation en décembre 2026.', 'Règles des drones dans le Golfe, en Égypte et aux États-Unis en 2026', 'Comparatif · décembre 2026', 'Où voler et quelle autorité décide ?'),
  'de': ('Drohnenregeln am Golf 2026: Länder im Vergleich', 'Drohnenregeln am Golf', 'Drohnenregeln in Saudi-Arabien, den VAE, Kuwait, Katar, Bahrain, Oman, Ägypten und den USA in einer Tabelle: zuständige Behörde und Stand Dezember 2026.', 'Drohnenregeln am Golf, in Ägypten und den USA 2026', 'Vergleich · Dezember 2026', 'Wo darf man fliegen, und welche Behörde ist zuständig?'),
  'es': ('Normas de drones en el Golfo 2026: comparación por país', 'Normas de drones en el Golfo', 'Normas de drones en Arabia Saudí, Emiratos, Kuwait, Catar, Baréin, Omán, Egipto y EE. UU. en una tabla: autoridad y situación en diciembre de 2026.', 'Normas de drones en el Golfo, Egipto y EE. UU. en 2026', 'Comparación · diciembre de 2026', '¿Dónde se puede volar y qué autoridad decide?')},
 'drone-rules-saudi-arabia': {
  'fr': ('Licence de drone en Arabie saoudite 2026 : règles GACA, enregistrement et examen', 'Règles des drones en Arabie saoudite', 'Règles des drones en Arabie saoudite : catégories de poids, limite de 120 m, enregistrement sur uas.gaca.gov.sa et examen GACA de 60 questions (réussite à 75 %).', 'Règles et licence de drone en Arabie saoudite', 'GACA · GACAR Part 107', 'Règles, enregistrement et examen, avec le numéro de section.'),
  'de': ('Drohnenlizenz Saudi-Arabien 2026: GACA-Regeln und Prüfung', 'Drohnenregeln in Saudi-Arabien', 'Drohnenregeln in Saudi-Arabien: Gewichtsklassen, Höhengrenze 120 m, Registrierung auf uas.gaca.gov.sa und GACA-Prüfung mit 60 Fragen (bestanden ab 75 %).', 'Drohnenregeln und Lizenz in Saudi-Arabien', 'GACA · GACAR Part 107', 'Regeln, Registrierung und Prüfung, mit Abschnittsnummern.'),
  'es': ('Licencia de dron en Arabia Saudí 2026: normas GACA y examen', 'Normas de drones en Arabia Saudí', 'Normas de drones en Arabia Saudí: categorías de peso, límite de 120 m, registro en uas.gaca.gov.sa y examen GACA de 60 preguntas (aprobado con 75 %).', 'Normas y licencia de dron en Arabia Saudí', 'GACA · GACAR Part 107', 'Normas, registro y examen, con el número de sección.')},
 'drone-rules-usa': {
  'fr': ('Licence de drone Part 107 de la FAA 2026 : règles et examen', 'Règles des drones aux États-Unis', 'Licence de drone aux États-Unis : TRUST et enregistrement pour le loisir, règles de la Part 107 (400 ft, 87 nœuds) et étapes de l’examen UAG de la FAA (60 questions, 70 %).', 'Règles de la FAA et licence de drone Part 107', 'FAA · Part 107', 'Loisir ou travail, les limites et comment se certifier, avec la section de chaque règle.'),
  'de': ('FAA-Drohnenlizenz Part 107 2026: Regeln und Prüfung', 'Drohnenregeln in den USA', 'Drohnenlizenz in den USA: TRUST und Registrierung für Hobbyflüge, Part-107-Grenzen (400 ft, 87 Knoten) und Schritte zur UAG-Prüfung der FAA (60 Fragen, 70 %).', 'FAA-Drohnenregeln und Lizenz nach Part 107', 'FAA · Part 107', 'Hobby oder Beruf, die Grenzen und der Weg zum Zeugnis, mit dem Abschnitt jeder Regel.')},
}

BODY = {'drone-rules-kuwait': (KW, KW_FAQ, G.KW_SRC, '/assets/share/kw-drone.jpg'),
        'drone-rules-qatar': (QA, QA_FAQ, G.QA_SRC, '/assets/share/qa-drone.jpg'),
        'drone-rules-bahrain': (BH, BH_FAQ, G.BH_SRC, '/assets/share/bh-drone.jpg'),
        'drone-rules-oman': (OM, OM_FAQ, G.OM_SRC, '/assets/share/sa-drone.jpg'),
        'drone-rules-gulf': ({l: gl_body(l) for l in ('fr', 'de', 'es')}, GL_FAQ, G.GL_SRC, '/assets/share/sa-drone.jpg')}

PAGES = {}
for slug, (body, faq, src, img) in BODY.items():
    PAGES[slug] = {l: P(slug, *T[slug][l][:6], body[l], faq[l], src, img) for l in ('fr', 'de', 'es')}
PAGES['drone-rules-saudi-arabia'] = {l: dict(title=T['drone-rules-saudi-arabia'][l][0], crumb=T['drone-rules-saudi-arabia'][l][1], desc=T['drone-rules-saudi-arabia'][l][2],
    h1=T['drone-rules-saudi-arabia'][l][3], eyebrow=T['drone-rules-saudi-arabia'][l][4], lead=T['drone-rules-saudi-arabia'][l][5],
    body=SA[l], faq=SA_FAQ[l], app='waypoint', checked=S.C, sources=S.SRC, related=['drone-rules-uae', 'drone-rules-gulf', 'drone-rules-usa'], img='/assets/share/sa-drone.jpg') for l in ('fr', 'de', 'es')}
PAGES['drone-rules-usa'] = {l: dict(title=T['drone-rules-usa'][l][0], crumb=T['drone-rules-usa'][l][1], desc=T['drone-rules-usa'][l][2],
    h1=T['drone-rules-usa'][l][3], eyebrow=T['drone-rules-usa'][l][4], lead=T['drone-rules-usa'][l][5],
    body=US[l], faq=US_FAQ[l], app='waypoint', checked=U.C, sources=U.SRC, related=U.REL, img='/assets/share/us-drone.jpg') for l in ('fr', 'de')}
