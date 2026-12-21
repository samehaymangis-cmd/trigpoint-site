# Hub page per language (/learn/{lang}/). Built last (file name sorts last) from every other page module.
import importlib, pathlib
HERE = pathlib.Path(__file__).parent
GROUPS = [('drone', ('drone-',)), ('pmp', ('pmp-',)), ('gisp', ('gisp-',)), ('geo', ('convert-', 'land-', 'gsd-', 'state-plane'))]
T = {
 'ar': dict(title='أدلة واختبارات مجانية: رخصة الدرون وPMP وGISP وأدوات المساحة', h1='أدلة واختبارات وأدوات مجانية', eyebrow='مقالات وأدلة',
   desc='اختبارات تجريبية مجانية لرخصة الدرون (GACA وFAA) وPMP 2026 وGISP، وقوانين الدرون في الخليج ومصر وأمريكا، وأدوات تحويل الإحداثيات وحساب مساحة الأرض.',
   lead='كل صفحة متراجعة من المصدر الرسمي ومكتوب عليها تاريخ المراجعة.', g={'drone': 'رخصة الدرون وقوانينه', 'pmp': 'امتحان PMP', 'gisp': 'شهادة GISP', 'geo': 'أدوات المساحة والإحداثيات'}),
 'en': dict(title='Free Guides and Tools: Drone Licence, PMP, GISP and Surveying', h1='Free guides, practice tests and tools', eyebrow='Guides and articles',
   desc='Free practice tests for the drone pilot licence (FAA Part 107 and GACA), PMP 2026 and GISP, drone rules for the Gulf states, Egypt and the USA, plus coordinate conversion and land area tools.',
   lead='Every page is checked against the official source and shows the date it was checked.', g={'drone': 'Drone licence and rules', 'pmp': 'PMP exam', 'gisp': 'GISP certification', 'geo': 'Surveying and coordinate tools'}),
 'ur': dict(title='مفت گائیڈز اور پریکٹس ٹیسٹ: ڈرون لائسنس، PMP اور زمین کا رقبہ', h1='مفت گائیڈز اور پریکٹس ٹیسٹ', eyebrow='گائیڈز',
   desc='ڈرون لائسنس (GACA اور FAA) اور PMP 2026 کے مفت پریکٹس ٹیسٹ، خلیج، مصر اور امریکہ میں ڈرون کے قوانین، EVM اور PERT کیلکولیٹر، ڈرون GSD کیلکولیٹر، کوآرڈینیٹس کی تبدیلی اور زمین کا رقبہ کیلکولیٹر، اردو میں۔',
   lead='ہر صفحہ سرکاری ذریعے سے چیک کیا گیا ہے۔', g={'drone': 'ڈرون لائسنس اور قوانین', 'pmp': 'PMP امتحان', 'geo': 'سروے کے ٹولز'}),
 'tr': dict(title='Ücretsiz Rehberler ve Araçlar: PMP 2026, Drone, Dönüm Hesaplama', h1='Ücretsiz rehberler ve araçlar', eyebrow='Rehberler',
   desc='PMP 2026 sınavı rehberi ve deneme testi, EVM ve PERT hesaplayıcı, Körfez ülkeleri, Suudi Arabistan, Mısır ve ABD drone kuralları, drone deneme sınavı, GSD hesaplayıcı, koordinat dönüşümü ve ücretsiz dönüm hesaplama.',
   lead='Her sayfa resmi kaynaktan kontrol edildi ve kontrol tarihi yazılı.', g={'drone': 'Drone kuralları', 'pmp': 'PMP sınavı', 'geo': 'Arazi ve koordinat araçları'}),
 'fr': dict(title='Guides et tests gratuits : licence drone, PMP, GISP et topographie', h1='Guides, tests et outils gratuits', eyebrow='Guides',
   desc='Tests gratuits pour la licence de drone (FAA Part 107 et GACA), le PMP 2026 et le GISP, règles des drones dans le Golfe, en Égypte et aux États-Unis, et outils de conversion de coordonnées et de surfaces.',
   lead='Chaque page est vérifiée auprès de la source officielle, avec la date de vérification.', g={'drone': 'Licence et règles drone', 'pmp': 'Examen PMP', 'gisp': 'Certification GISP', 'geo': 'Outils de topographie et de coordonnées'}),
 'de': dict(title='Kostenlose Ratgeber und Tests: Drohnenlizenz, PMP, GISP, Vermessung', h1='Kostenlose Ratgeber, Tests und Tools', eyebrow='Ratgeber',
   desc='Kostenlose Übungstests für die Drohnenlizenz (FAA Part 107 und GACA), PMP 2026 und GISP, Drohnenregeln am Golf, in Ägypten und den USA sowie Werkzeuge für Koordinaten und Flächen.',
   lead='Jede Seite ist anhand der offiziellen Quelle geprüft, mit Prüfdatum.', g={'drone': 'Drohnenlizenz und -regeln', 'pmp': 'PMP-Prüfung', 'gisp': 'GISP-Zertifizierung', 'geo': 'Vermessungs- und Koordinatenwerkzeuge'}),
 'es': dict(title='Guías y tests gratis: licencia de dron, PMP, GISP y topografía', h1='Guías, tests y herramientas gratis', eyebrow='Guías',
   desc='Tests gratis para la licencia de dron (FAA Parte 107 y GACA), el PMP 2026 y el GISP, normas de drones en el Golfo, Egipto y EE. UU., y herramientas de coordenadas y superficies.',
   lead='Cada página está verificada con la fuente oficial e indica la fecha de revisión.', g={'drone': 'Licencia y normas de drones', 'pmp': 'Examen PMP', 'gisp': 'Certificación GISP', 'geo': 'Herramientas de topografía y coordenadas'}),
}

def _pages():
    out = {}
    for f in sorted(HERE.glob('pages_*.py')):
        if f.stem == __name__: continue
        m = importlib.import_module(f.stem)
        for slug, langs in m.PAGES.items():
            out.setdefault(slug, {}).update(langs)
    return out

def _hub(lang, all_pages):
    t = T[lang]; body = ''
    for g, prefixes in GROUPS:
        items = [(s, all_pages[s][lang]) for s in all_pages if lang in all_pages[s] and s.startswith(prefixes)]
        if not items: continue
        body += f'<h2>{t["g"][g]}</h2><div class="lp-hub">' + ''.join(
            f'<a href="/learn/{lang}/{s}"><b>{p.get("crumb", p["h1"])}</b><span>{p["lead"]}</span></a>' for s, p in items) + '</div>'
    return dict(title=t['title'], desc=t['desc'], h1=t['h1'], eyebrow=t['eyebrow'], lead=t['lead'], body=body, crumb=t['h1'])

_all = _pages()
PAGES = {'index': {l: _hub(l, _all) for l in T if any(l in v for v in _all.values())}}
