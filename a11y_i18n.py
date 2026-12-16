"""Screen-reader labels (aria-label, alt) in each site language.
stamp.py puts them into every page by its <html lang>, and copies them into urllang.js (window.TPL),
where the scripts use them for pictures and buttons they draw, and when the language changes on the page."""
import re, json
L = {
 'en': dict(menu='Open menu', lang='Choose language', langLabel='Language', home='Trigpoint Studio home', crumb='Breadcrumb',
            illus='Trigpoint Studio product suite illustration', zoomIn='Zoom in', zoomOut='Zoom out', prev='Previous', next='Next',
            close='Close', send='Send', shot='{a} app screenshot', screen='{a}, screen {n}', cover='{a}', video='{a} intro video',
            plus='Add one', minus='Remove one', vidSum='What the video shows (no sound)', reviews='What customers say'),
 'ar': dict(menu='فتح القائمة', lang='اختر اللغة', langLabel='اللغة', home='الصفحة الرئيسية لـ Trigpoint Studio', crumb='مسار التنقل',
            illus='رسم توضيحي لتطبيقات Trigpoint Studio', zoomIn='تكبير', zoomOut='تصغير', prev='السابق', next='التالي',
            close='إغلاق', send='إرسال', shot='لقطة شاشة من تطبيق {a}', screen='{a}، الشاشة {n}', cover='{a}', video='فيديو تعريفي بتطبيق {a}',
            plus='زيادة واحد', minus='إنقاص واحد', vidSum='محتوى الفيديو مكتوب (الفيديو من غير صوت)', reviews='آراء العملاء'),
 'ur': dict(menu='مینو کھولیں', lang='زبان منتخب کریں', langLabel='زبان', home='Trigpoint Studio ہوم پیج', crumb='صفحے کا راستہ',
            illus='Trigpoint Studio ایپس کی تصویر', zoomIn='بڑا کریں', zoomOut='چھوٹا کریں', prev='پچھلا', next='اگلا',
            close='بند کریں', send='بھیجیں', shot='{a} ایپ کا اسکرین شاٹ', screen='{a}، اسکرین {n}', cover='{a}', video='{a} کی تعارفی ویڈیو',
            plus='ایک بڑھائیں', minus='ایک کم کریں', vidSum='ویڈیو میں کیا ہے (بغیر آواز)', reviews='صارفین کی رائے'),
 'tr': dict(menu='Menüyü aç', lang='Dil seçin', langLabel='Dil', home='Trigpoint Studio ana sayfa', crumb='Sayfa yolu',
            illus='Trigpoint Studio uygulamaları çizimi', zoomIn='Yakınlaştır', zoomOut='Uzaklaştır', prev='Önceki', next='Sonraki',
            close='Kapat', send='Gönder', shot='{a} uygulamasından ekran görüntüsü', screen='{a}, ekran {n}', cover='{a}', video='{a} tanıtım videosu',
            plus='Bir artır', minus='Bir azalt', vidSum='Videoda neler var (sessiz)', reviews='Müşteri yorumları'),
 'fr': dict(menu='Ouvrir le menu', lang='Choisir la langue', langLabel='Langue', home='Accueil Trigpoint Studio', crumb='Fil d’Ariane',
            illus='Illustration des applications Trigpoint Studio', zoomIn='Zoom avant', zoomOut='Zoom arrière', prev='Précédent', next='Suivant',
            close='Fermer', send='Envoyer', shot='Capture d’écran de l’application {a}', screen='{a}, écran {n}', cover='{a}', video='Vidéo de présentation de {a}',
            plus='Ajouter un', minus='Retirer un', vidSum='Contenu de la vidéo (sans son)', reviews='Avis des clients'),
 'de': dict(menu='Menü öffnen', lang='Sprache wählen', langLabel='Sprache', home='Trigpoint Studio Startseite', crumb='Brotkrumen-Navigation',
            illus='Illustration der Trigpoint Studio Apps', zoomIn='Vergrößern', zoomOut='Verkleinern', prev='Zurück', next='Weiter',
            close='Schließen', send='Senden', shot='Screenshot der App {a}', screen='{a}, Bildschirm {n}', cover='{a}', video='Einführungsvideo zu {a}',
            plus='Eins mehr', minus='Eins weniger', vidSum='Was das Video zeigt (ohne Ton)', reviews='Kundenstimmen'),
 'es': dict(menu='Abrir menú', lang='Elegir idioma', langLabel='Idioma', home='Inicio de Trigpoint Studio', crumb='Ruta de navegación',
            illus='Ilustración de las apps de Trigpoint Studio', zoomIn='Acercar', zoomOut='Alejar', prev='Anterior', next='Siguiente',
            close='Cerrar', send='Enviar', shot='Captura de pantalla de la app {a}', screen='{a}, pantalla {n}', cover='{a}', video='Vídeo de presentación de {a}',
            plus='Añadir uno', minus='Quitar uno', vidSum='Qué muestra el vídeo (sin sonido)', reviews='Opiniones de clientes'),
}
KEYS = ('menu', 'lang', 'home', 'crumb', 'illus', 'zoomIn', 'zoomOut', 'prev', 'next', 'close', 'send')
# any language's word for a key -> key, so a page can be moved from one language to another
_back = {}
for _lg, _d in L.items():
    for _k in KEYS: _back.setdefault(_d[_k], _k)
for _lg, _d in L.items():
    _back.setdefault(_d['langLabel'], 'langLabel')
_aria = re.compile(r'aria-label="([^"]+)"')
_lab = re.compile(r'(<label class="sr-only" for="language">)([^<]*)(</label>)')

def apply(s):
    m = re.search(r'<html lang="([a-z]+)"', s)
    d = L.get(m.group(1) if m else 'ar', L['en'])
    s = _aria.sub(lambda m: f'aria-label="{d[_back[m.group(1)]]}"' if m.group(1) in _back else m.group(0), s)
    return _lab.sub(lambda m: m.group(1) + d['langLabel'] + m.group(3), s)

def js():
    return json.dumps(L, ensure_ascii=False, separators=(',', ':'))
