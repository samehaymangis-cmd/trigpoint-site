#!/usr/bin/env python3
"""Builds the in-app help data for each paid app from the site's assistant knowledge (kb.js + guides.js).
Run from the site root:  python3 app-help/build.py
Writes app-help/dist/<app>/tp-help-data.js plus copies of tp-help.js and minisearch.min.js, ready to drop into the app's www folder.

What changes from the site:
- Only this app's topics + the general ones.
- No bundles, discount codes, offers or wallet numbers (owner's rule, 23 Dec 2026: the app shows only the original price;
  the price in pounds is allowed). Every buying question gets one answer that points to the purchase page.
- Answers that differ in the app's own version 1.0.0 come from app_facts.py; only the app's interface languages are kept.
- Guide steps keep their text; their site images are left out."""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import app_facts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, 'app-help')
APPS = {'waypoint107': 'Waypoint 107', 'benchmark-gisp': 'Benchmark GISP', 'baseline-pmp': 'Baseline PMP'}
LANGS = ['ar', 'en', 'ur', 'tr', 'fr', 'de', 'es']
# every 'buy' topic is replaced by BUY below, except the free version one
DROP_CATS = {'buy'}
KEEP = {'trial'}

BUY = {
 'ar': ['كيف أشتري النسخة الكاملة؟',
        'شراء سعر بكام كام تكلفة دفع ادفع فلوس كود خصم عرض باقة فودافون كاش انستاباي فيزا جنيه ريال دولار اشتري النسخه الكامله ازاي اشتري',
        'افتح صفحة «الشراء والتفعيل» في التطبيق. فيها السعر وطريقة الدفع والتفعيل. ولأي سؤال عن الدفع راسلنا على واتساب.',
        'كل خطوات الشراء في صفحة «الشراء والتفعيل» داخل التطبيق: السعر، وطرق الدفع، ورقم جهازك الذي يُرسل مع الطلب، وطريقة التفعيل بعد الدفع. ولأي سؤال عن الدفع، أو إذا أردت الدفع بعملة بلدك، راسلنا على واتساب.'],
 'en': ['How do I buy the full version?',
        'buy price cost how much pay payment discount code offer bundle card wallet currency dollars purchase full version',
        'Open «Purchase & activation» in the app. It shows the price, how to pay and how to activate. For any payment question, message us on WhatsApp.',
        'Everything about buying is on the app\'s «Purchase & activation» page: the price, the payment options for your country, your device ID that goes with the order, and how activation works after you pay. If you have a payment question or want to pay in your own currency, message us on WhatsApp.'],
 'ur': ['مکمل ورژن کیسے خریدیں؟',
        'خریدنا قیمت کتنے ادائیگی رعایت کوڈ آفر بنڈل کارڈ کرنسی ریال روپے ڈالر مکمل ورژن',
        'ایپ میں «خریداری اور ایکٹیویشن» کھولیں۔ وہاں قیمت، ادائیگی اور ایکٹیویشن کا طریقہ موجود ہے۔ ادائیگی کے کسی سوال کے لیے ہمیں WhatsApp پر پیغام بھیجیں۔',
        'خریداری کی ہر تفصیل ایپ کے «خریداری اور ایکٹیویشن» صفحے پر ہے: قیمت، آپ کے ملک کے لیے ادائیگی کے طریقے، آرڈر کے ساتھ جانے والا ڈیوائس آئی ڈی، اور ادائیگی کے بعد ایکٹیویشن۔ ادائیگی کا کوئی سوال ہو یا اپنی کرنسی میں ادا کرنا چاہیں تو WhatsApp پر لکھیں۔'],
 'tr': ['Tam sürümü nasıl satın alırım?',
        'satın al fiyat ne kadar ödeme indirim kod teklif paket kart para birimi dolar tam sürüm',
        'Uygulamada «Satın alma ve etkinleştirme» sayfasını açın. Fiyat, ödeme ve etkinleştirme adımları orada. Ödemeyle ilgili sorular için bize WhatsApp\'tan yazın.',
        'Satın almayla ilgili her şey uygulamadaki «Satın alma ve etkinleştirme» sayfasında: fiyat, ülkeniz için ödeme yolları, siparişle giden cihaz kimliğiniz ve ödemeden sonra etkinleştirme. Ödeme sorunuz varsa ya da kendi para biriminizle ödemek isterseniz WhatsApp\'tan yazın.'],
 'fr': ['Comment acheter la version complète ?',
        'acheter prix combien payer paiement remise code offre pack carte devise dollars version complète',
        'Ouvrez « Achat et activation » dans l\'application : prix, paiement et activation y sont expliqués. Pour toute question sur le paiement, écrivez-nous sur WhatsApp.',
        'Tout ce qui concerne l\'achat se trouve sur la page « Achat et activation » de l\'application : le prix, les moyens de paiement pour votre pays, l\'identifiant de l\'appareil joint à la commande et l\'activation après paiement. Pour une question de paiement ou pour payer dans votre devise, écrivez-nous sur WhatsApp.'],
 'de': ['Wie kaufe ich die Vollversion?',
        'kaufen preis wie viel kosten zahlen zahlung rabatt code angebot paket karte währung dollar vollversion',
        'Öffnen Sie in der App „Kauf und Aktivierung“. Dort stehen Preis, Zahlung und Aktivierung. Bei Fragen zur Zahlung schreiben Sie uns auf WhatsApp.',
        'Alles zum Kauf finden Sie in der App unter „Kauf und Aktivierung“: den Preis, die Zahlungswege für Ihr Land, Ihre Geräte-ID für die Bestellung und die Aktivierung nach der Zahlung. Bei Fragen zur Zahlung oder wenn Sie in Ihrer Währung zahlen möchten, schreiben Sie uns auf WhatsApp.'],
 'es': ['¿Cómo compro la versión completa?',
        'comprar precio cuánto cuesta pagar pago descuento código oferta paquete tarjeta moneda dólares versión completa',
        'Abre «Compra y activación» en la app: ahí verás el precio, el pago y la activación. Si tienes dudas sobre el pago, escríbenos por WhatsApp.',
        'Todo sobre la compra está en la página «Compra y activación» de la app: el precio, las formas de pago para tu país, el ID del dispositivo que va con el pedido y la activación después de pagar. Si tienes dudas sobre el pago o quieres pagar en tu moneda, escríbenos por WhatsApp.'],
}

# paying from Egypt, inside the app: no amounts (the purchase page shows the price in pounds) and no wallet numbers
PAY_EG = {
 'ar': ['هل يمكنني الدفع بالجنيه المصري؟', 'جنيه بالجنيه مصر مصري من مصر فودافون كاش انستاباي محفظه تحويل',
        'أيوه 🇪🇬 لو إنت في مصر تقدر تدفع بالجنيه المصري بسهولة من فودافون كاش أو إنستاباي. السعر بالجنيه مكتوب في صفحة «الشراء والتفعيل»، وابعتلنا على واتساب ونبعتلك طريقة الدفع.',
        'أيوه 🇪🇬 لو إنت في مصر تقدر تدفع بالجنيه المصري بسهولة من فودافون كاش أو إنستاباي.\n1. السعر بالجنيه مكتوب في صفحة «الشراء والتفعيل» في التطبيق.\n2. ابعتلنا على واتساب ونبعتلك طريقة الدفع.\n3. بعد ما تحوّل، ابعت صورة الإيصال ورقم جهازك في نفس المحادثة، ونبعتلك التفعيل.\nولو التطبيق ما اشتغلش على جهازك ومقدرناش نصلحه، فلوسك بترجعلك كاملة خلال 7 أيام.'],
 'en': ['Can I pay in Egyptian pounds?', 'egyptian pound pounds egp egypt vodafone cash instapay wallet transfer',
        'Yes 🇪🇬 If you’re in Egypt you can pay in Egyptian pounds the easy way, by Vodafone Cash or InstaPay. The price in pounds is on the «Purchase & activation» page; message us on WhatsApp and we send you the payment details.',
        'Yes 🇪🇬 If you’re in Egypt you can pay in Egyptian pounds the easy way, by Vodafone Cash or InstaPay.\n1. The price in pounds is on the app’s «Purchase & activation» page.\n2. Message us on WhatsApp and we send you the payment details.\n3. After paying, send the receipt and your device ID in the same chat and we send your activation.\nIf the app doesn’t work on your device and we can’t fix it, you get a full refund within 7 days.'],
 'ur': ['کیا میں مصری پاؤنڈ میں ادائیگی کر سکتا ہوں؟', 'مصری پاؤنڈ مصر ووڈافون کیش انسٹاپے والیٹ',
        'جی ہاں 🇪🇬 اگر آپ مصر میں ہیں تو Vodafone Cash یا InstaPay سے مصری پاؤنڈ میں آسانی سے ادائیگی کر سکتے ہیں۔ پاؤنڈ میں قیمت «خریداری اور ایکٹیویشن» صفحے پر ہے؛ WhatsApp پر لکھیں، ہم ادائیگی کی تفصیل بھیج دیں گے۔',
        'جی ہاں 🇪🇬 اگر آپ مصر میں ہیں تو Vodafone Cash یا InstaPay سے مصری پاؤنڈ میں آسانی سے ادائیگی کر سکتے ہیں۔ پاؤنڈ میں قیمت ایپ کے «خریداری اور ایکٹیویشن» صفحے پر ہے۔ WhatsApp پر لکھیں، ہم ادائیگی کی تفصیل بھیجیں گے۔ ادائیگی کے بعد رسید اور ڈیوائس ID اسی چیٹ میں بھیجیں، ہم ایکٹیویشن بھیج دیں گے۔'],
 'tr': ['Mısır lirasıyla ödeyebilir miyim?', 'mısır lirası egp mısır vodafone cash instapay cüzdan',
        'Evet 🇪🇬 Mısır’daysanız Vodafone Cash veya InstaPay ile Mısır lirasıyla kolayca ödeyebilirsiniz. Lira fiyatı «Satın alma ve etkinleştirme» sayfasında; WhatsApp’tan yazın, ödeme bilgilerini gönderelim.',
        'Evet 🇪🇬 Mısır’daysanız Vodafone Cash veya InstaPay ile Mısır lirasıyla kolayca ödeyebilirsiniz. Lira fiyatı uygulamanın «Satın alma ve etkinleştirme» sayfasında. WhatsApp’tan yazın, ödeme bilgilerini gönderelim. Ödemeden sonra dekontu ve cihaz kimliğinizi aynı sohbette gönderin, etkinleştirmenizi gönderelim.'],
 'fr': ['Puis-je payer en livres égyptiennes ?', 'livre égyptienne egp égypte vodafone cash instapay portefeuille',
        'Oui 🇪🇬 En Égypte, vous pouvez payer facilement en livres égyptiennes par Vodafone Cash ou InstaPay. Le prix en livres figure sur la page « Achat et activation » ; écrivez-nous sur WhatsApp et nous vous envoyons les moyens de paiement.',
        'Oui 🇪🇬 En Égypte, vous pouvez payer facilement en livres égyptiennes par Vodafone Cash ou InstaPay. Le prix en livres figure sur la page « Achat et activation » de l’appli. Écrivez-nous sur WhatsApp et nous vous envoyons les moyens de paiement. Après le paiement, envoyez le reçu et l’identifiant de l’appareil dans la même conversation et nous vous envoyons l’activation.'],
 'de': ['Kann ich in ägyptischen Pfund bezahlen?', 'ägyptisches pfund egp ägypten vodafone cash instapay wallet',
        'Ja 🇪🇬 In Ägypten können Sie bequem in ägyptischen Pfund per Vodafone Cash oder InstaPay zahlen. Den Preis in Pfund finden Sie auf der Seite „Kauf und Aktivierung“; schreiben Sie uns per WhatsApp und wir senden Ihnen die Zahlungsdaten.',
        'Ja 🇪🇬 In Ägypten können Sie bequem in ägyptischen Pfund per Vodafone Cash oder InstaPay zahlen. Den Preis in Pfund finden Sie auf der Seite „Kauf und Aktivierung“ der App. Schreiben Sie uns per WhatsApp und wir senden Ihnen die Zahlungsdaten. Senden Sie nach der Zahlung Beleg und Geräte-ID im selben Chat, dann senden wir Ihre Aktivierung.'],
 'es': ['¿Puedo pagar en libras egipcias?', 'libra egipcia egp egipto vodafone cash instapay billetera',
        'Sí 🇪🇬 Si estás en Egipto puedes pagar fácil en libras egipcias con Vodafone Cash o InstaPay. El precio en libras está en la página «Compra y activación»; escríbenos por WhatsApp y te enviamos los datos de pago.',
        'Sí 🇪🇬 Si estás en Egipto puedes pagar fácil en libras egipcias con Vodafone Cash o InstaPay. El precio en libras está en la página «Compra y activación» de la app. Escríbenos por WhatsApp y te enviamos los datos de pago. Después de pagar, envía el comprobante y el ID del dispositivo en el mismo chat y te enviamos la activación.'],
}

# extra everyday words people type in the app (Egyptian and Gulf Arabic, plain English), added to the search keywords only
EXTRA_KW = {
 'ar': {'guarantee': 'رسمي رسميين معتمد معتمدين مضمون ضمان هنجح انجح',
        'windows': 'كمبيوتر الكمبيوتر لابتوب اللابتوب بي سي انزله انزل انصب تنصيب',
        'android': 'موبايل الموبايل تليفون جوال انزله انزل',
        'devices': 'موبايلين جهازين تلفونين اكتر من جهاز كام جهاز',
        'support': 'ابعتلكم اكلمكم اكلمكو اتواصل تواصل رقمكم ايميلكم مشكله عطل',
        'activate': 'مش راضي يتفعل الكود رقم الجهاز ملف الترخيص'},
 'en': {'guarantee': 'official certified accredited guaranteed pass', 'windows': 'pc laptop computer desktop',
        'devices': 'two phones two devices how many', 'support': 'contact reach message problem bug'},
}

def load(name, var):
    s = open(os.path.join(ROOT, name), encoding='utf8').read().strip()
    pre = 'window.%s=' % var
    if not s.startswith(pre): sys.exit('unexpected format: ' + name)
    return json.loads(s[len(pre):].rstrip(';'))

def build():
    kb, guides = load('kb.js', 'KB'), load('guides.js', 'GUIDES')
    out_root = os.path.join(HERE, 'dist')
    shutil.rmtree(out_root, ignore_errors=True)
    report = []
    for app, name in APPS.items():
        meta = {k: v for k, v in kb['meta'].items()
                if v[0] in ('all', app) and (v[1] not in DROP_CATS or k in KEEP)}
        data = {'app': app, 'name': name, 'built': None, 'cats': {}, 't': {}, 'rel': {}, 'play': {}}
        for k, (a, cat, rel) in meta.items():
            data['cats'][k] = cat
            data['rel'][k] = [r for r in rel if r in meta]
        data['cats']['buy'] = 'buy'; data['rel']['buy'] = ['pay_eg', 'activate', 'refund']
        data['cats']['pay_eg'] = 'buy'; data['rel']['pay_eg'] = ['buy', 'activate', 'howlong']
        app_langs = [l for l in LANGS if l in (guides.get(app) or {})] or LANGS
        for l in app_langs:
            items = {k: list(kb['t'][l][k]) for k in meta if k in kb['t'].get(l, {})}
            for k, extra in EXTRA_KW.get(l, {}).items():
                if k in items: items[k][1] += ' ' + extra
            items['buy'] = BUY[l]
            items['pay_eg'] = [PAY_EG[l][0], PAY_EG[l][1], '', '']
            for i, st in enumerate((guides.get(app) or {}).get(l) or []):
                body = ' '.join([x for x in [st.get('d')] + (st.get('pts') or []) if x])
                gid = 'g%d' % i
                items[gid] = [st['t'], name, body + (' — ' + st['tip'] if st.get('tip') else ''),
                              body + ('\n• ' + st['tip'] if st.get('tip') else '')]
                data['cats'][gid] = 'guide'; data['rel'].setdefault(gid, [])
            app_facts.apply(app, name, items, l)
            data['play'][l] = app_facts.apply13(app, name, items, l)   # Google Play build answers
            app_facts.apply_live(app, name, items, l, data['play'][l])
            data['t'][l] = items
        # the "which app" topic and anything still naming a discount must not slip through
        shown = {l: {k: [v[0], v[2], v[3]] for k, v in data['t'][l].items() if k != 'pay_eg'} for l in data['t']}   # pay_eg names the wallets on purpose   # keywords (v[1]) are search-only
        txt = json.dumps(shown, ensure_ascii=False)
        for bad in ['خصم', 'discount', 'Vodafone', 'فودافون', 'InstaPay', 'إنستاباي', 'trigpointstudio.com/pricing', 'باقة', 'bundle ']:
            if bad in txt:
                where = [(l, k) for l in shown for k, v in shown[l].items() if bad in ' '.join(v)]
                report.append('%s: "%s" in %s' % (app, bad, where[:6]))
        d = os.path.join(out_root, app)
        os.makedirs(d)
        with open(os.path.join(d, 'tp-help-data.js'), 'w', encoding='utf8') as f:
            f.write('/* Trigpoint in-app help: generated by app-help/build.py from the site knowledge base. Do not edit by hand. */\n')
            f.write('window.TPHELP_DATA=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
        for fn in ['tp-help.js', 'tp-help-boot.js', 'minisearch.min.js', 'minisearch-LICENSE.txt']:
            shutil.copy(os.path.join(HERE, fn), d)
        n = len(data['t']['en'])
        print('%-15s %3d topics, %s KB' % (app, n, round(os.path.getsize(os.path.join(d, 'tp-help-data.js')) / 1024)))
    if report:
        print('\nCHECK (words that may mean prices or offers):'); print('\n'.join(report))

if __name__ == '__main__':
    build()
