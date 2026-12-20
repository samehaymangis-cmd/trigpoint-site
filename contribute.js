/* contribute.js — the "Share your tool" form on /contribute (all languages).
   The page sets window.TP_CONTRIB = {lang, api, sitekey}. The form is sent as JSON to the counter Worker (/submit),
   which checks Turnstile, stores it in D1 for review and never publishes the e-mail address.
   If the Worker says it is not open yet, or no Turnstile site key is set, the form shows a "coming soon" note. */
(function () {
  const C = window.TP_CONTRIB || {}, L = C.lang || document.documentElement.lang || 'ar';
  const M = {
    ar: { check: "بقي خطوة واحدة: أرسلنا رابط تأكيد إلى بريدك. افتحه خلال 7 أيام لتصل أداتك إلى المراجعة. إن لم تجده فابحث في الرسائل غير المرغوب فيها.", mail: "لم نستطع إرسال رسالة التأكيد إلى بريدك. تأكد من العنوان وحاول مرة أخرى.", closed: 'يبدأ استقبال المشاركات قريبًا. إن كانت لديك أداة الآن فأرسلها إلى info@trigpointstudio.com.', sending: 'جارٍ الإرسال…', send: 'أرسل الأداة للمراجعة', done: 'وصلتنا أداتك، شكرًا لك! سنراجعها ونراسلك على بريدك قبل النشر.', fields: 'راجع الحقول المعلَّمة بالأحمر.', captcha: 'لم يكتمل التحقق من أنك لست روبوتًا. حاول مرة أخرى.', limit: 'وصلت إلى حد الإرسال اليومي. حاول غدًا.', fail: 'حدثت مشكلة في الإرسال. حاول مرة أخرى أو راسلنا على info@trigpointstudio.com.', wait: 'انتظر لحظة حتى يكتمل التحقق.' },
    en: { check: "One more step: we sent a confirmation link to your email. Open it within 7 days so your tool reaches review. If you can’t find it, check your spam folder.", mail: "We couldn’t send the confirmation email. Check the address and try again.", closed: 'Submissions open soon. If you have a tool now, email info@trigpointstudio.com.', sending: 'Sending…', send: 'Send the tool for review', done: 'We received your tool, thank you! We will review it and email you before publishing.', fields: 'Please check the fields marked in red.', captcha: 'The human check did not complete. Please try again.', limit: 'You reached today’s sending limit. Please try again tomorrow.', fail: 'Something went wrong. Try again or email info@trigpointstudio.com.', wait: 'Please wait a moment for the check to finish.' },
    ur: { check: "ایک قدم باقی ہے: ہم نے آپ کے ای میل پر تصدیقی لنک بھیجا ہے۔ اسے 7 دن کے اندر کھولیں تاکہ ٹول جائزے میں پہنچے۔ نہ ملے تو اسپام فولڈر دیکھیں۔", mail: "ہم تصدیقی ای میل نہیں بھیج سکے۔ پتہ چیک کر کے دوبارہ کوشش کریں۔", closed: 'جمع کرانے کا سلسلہ جلد شروع ہوگا۔ ابھی ٹول ہو تو info@trigpointstudio.com پر بھیجیں۔', sending: 'بھیجا جا رہا ہے…', send: 'ٹول جائزے کے لیے بھیجیں', done: 'آپ کا ٹول موصول ہوگیا، شکریہ! ہم جائزہ لے کر شائع کرنے سے پہلے ای میل کریں گے۔', fields: 'سرخ نشان والے خانے دیکھیں۔', captcha: 'انسانی تصدیق مکمل نہیں ہوئی۔ دوبارہ کوشش کریں۔', limit: 'آج کی حد پوری ہوگئی۔ کل کوشش کریں۔', fail: 'کچھ غلط ہوگیا۔ دوبارہ کوشش کریں یا info@trigpointstudio.com پر ای میل کریں۔', wait: 'تصدیق مکمل ہونے تک انتظار کریں۔' },
    tr: { check: "Bir adım kaldı: e-postanıza bir onay bağlantısı gönderdik. Aracınızın incelemeye ulaşması için 7 gün içinde açın. Bulamazsanız istenmeyen klasörüne bakın.", mail: "Onay e-postası gönderilemedi. Adresi kontrol edip tekrar deneyin.", closed: 'Gönderimler yakında açılıyor. Şimdi bir aracınız varsa info@trigpointstudio.com adresine yazın.', sending: 'Gönderiliyor…', send: 'Aracı incelemeye gönder', done: 'Aracınız bize ulaştı, teşekkürler! İnceleyip yayınlamadan önce size e-posta göndereceğiz.', fields: 'Kırmızı işaretli alanları kontrol edin.', captcha: 'İnsan doğrulaması tamamlanmadı. Tekrar deneyin.', limit: 'Bugünkü gönderim sınırına ulaştınız. Yarın tekrar deneyin.', fail: 'Bir sorun oluştu. Tekrar deneyin ya da info@trigpointstudio.com adresine yazın.', wait: 'Doğrulamanın bitmesini bekleyin.' },
    fr: { check: "Plus qu’une étape : nous avons envoyé un lien de confirmation à votre e-mail. Ouvrez-le sous 7 jours pour que votre outil passe en relecture. Introuvable ? Regardez dans les spams.", mail: "Impossible d’envoyer l’e-mail de confirmation. Vérifiez l’adresse et réessayez.", closed: 'Les envois ouvrent bientôt. Si vous avez un outil maintenant, écrivez à info@trigpointstudio.com.', sending: 'Envoi…', send: 'Envoyer l’outil pour relecture', done: 'Nous avons reçu votre outil, merci ! Nous le relisons et vous écrivons avant publication.', fields: 'Vérifiez les champs marqués en rouge.', captcha: 'La vérification n’a pas abouti. Réessayez.', limit: 'Limite d’envois du jour atteinte. Réessayez demain.', fail: 'Un problème est survenu. Réessayez ou écrivez à info@trigpointstudio.com.', wait: 'Patientez le temps de la vérification.' },
    de: { check: "Noch ein Schritt: Wir haben Ihnen einen Bestätigungslink per E-Mail geschickt. Öffnen Sie ihn innerhalb von 7 Tagen, damit Ihr Tool in die Prüfung kommt. Nicht gefunden? Sehen Sie im Spam-Ordner nach.", mail: "Die Bestätigungs-E-Mail konnte nicht gesendet werden. Prüfen Sie die Adresse und versuchen Sie es erneut.", closed: 'Einsendungen sind bald möglich. Wenn Sie jetzt ein Tool haben, schreiben Sie an info@trigpointstudio.com.', sending: 'Wird gesendet…', send: 'Tool zur Prüfung senden', done: 'Wir haben Ihr Tool erhalten, danke! Wir prüfen es und melden uns per E-Mail vor der Veröffentlichung.', fields: 'Bitte prüfen Sie die rot markierten Felder.', captcha: 'Die Prüfung wurde nicht abgeschlossen. Bitte erneut versuchen.', limit: 'Tageslimit erreicht. Bitte morgen erneut versuchen.', fail: 'Etwas ist schiefgelaufen. Erneut versuchen oder an info@trigpointstudio.com schreiben.', wait: 'Bitte warten, bis die Prüfung abgeschlossen ist.' },
    es: { check: "Falta un paso: te enviamos un enlace de confirmación al correo. Ábrelo en 7 días para que tu herramienta pase a revisión. Si no lo ves, revisa la carpeta de spam.", mail: "No pudimos enviar el correo de confirmación. Revisa la dirección e inténtalo de nuevo.", closed: 'Los envíos abren pronto. Si ya tienes una herramienta, escribe a info@trigpointstudio.com.', sending: 'Enviando…', send: 'Enviar la herramienta a revisión', done: '¡Recibimos tu herramienta, gracias! La revisamos y te escribimos antes de publicarla.', fields: 'Revisa los campos marcados en rojo.', captcha: 'La verificación no se completó. Inténtalo de nuevo.', limit: 'Llegaste al límite de envíos de hoy. Inténtalo mañana.', fail: 'Algo salió mal. Inténtalo de nuevo o escribe a info@trigpointstudio.com.', wait: 'Espera a que termine la verificación.' }
  };
  const t = k => (M[L] || M.en)[k];
  const form = document.getElementById('cf-form');
  if (!form) return;
  const msg = document.getElementById('cf-msg'), btn = form.querySelector('button[type=submit]'), closed = document.getElementById('cf-closed');
  let widget = null;

  function say(text, kind) { msg.textContent = text || ''; msg.className = 'cf-msg' + (kind ? ' ' + kind : ''); }
  function shut() { closed.textContent = t('closed'); closed.hidden = false; btn.disabled = true; }

  // fields that only matter for one choice
  function toggles() {
    form.querySelectorAll('[data-when]').forEach(box => {
      const [name, val] = box.dataset.when.split('='), on = form.elements[name] && form.elements[name].value === val;
      box.hidden = !on;
      box.querySelectorAll('input,textarea,select').forEach(i => { i.required = on; if (!on) i.value = ''; });
    });
  }
  form.addEventListener('change', toggles); toggles();

  function loadTurnstile() {
    window.tpTurnstile = () => {
      widget = window.turnstile.render('#cf-ts', { sitekey: C.sitekey, language: L, action: 'contribute', theme: 'light' });
    };
    const s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=tpTurnstile';
    s.async = true; s.defer = true; document.head.appendChild(s);
  }

  if (!C.api || !C.sitekey) shut();
  else fetch(C.api + '/submit').then(r => r.ok ? r.json() : { open: false }).then(d => d.open ? loadTurnstile() : shut()).catch(shut);

  form.addEventListener('submit', async e => {
    e.preventDefault();
    form.querySelectorAll('.cf-bad').forEach(x => x.classList.remove('cf-bad'));
    if (!form.reportValidity()) return;
    const token = window.turnstile && widget !== null ? window.turnstile.getResponse(widget) : '';
    if (!token) { say(t('wait'), 'warn'); return; }
    const data = { lang: L, token };
    for (const el of form.elements) {
      if (!el.name) continue;
      data[el.name] = el.type === 'checkbox' ? el.checked : el.value;
    }
    btn.disabled = true; say(t('sending'));
    try {
      const r = await fetch(C.api + '/submit', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
      const d = await r.json().catch(() => ({}));
      if (d.ok) {
        form.hidden = true;
        const done = document.getElementById('cf-done'); done.textContent = t(d.confirm ? 'check' : 'done'); done.hidden = false;
        done.scrollIntoView({ behavior: 'smooth', block: 'center' });
        return;
      }
      if (d.error === 'fields') {
        (d.fields || []).forEach(n => { const el = form.elements[n]; if (el) (el.closest('label') || el).classList.add('cf-bad'); });
        const first = form.querySelector('.cf-bad'); if (first) first.scrollIntoView({ behavior: 'smooth', block: 'center' });
        say(t('fields'), 'err');
      } else if (d.error === 'captcha') say(t('captcha'), 'err');
      else if (d.error === 'limit') say(t('limit'), 'err');
      else if (d.error === 'mail') say(t('mail'), 'err');
      else if (d.error === 'closed') { say(''); shut(); }
      else say(t('fail'), 'err');
    } catch { say(t('fail'), 'err'); }
    if (window.turnstile && widget !== null) window.turnstile.reset(widget);
    btn.disabled = false;
  });
})();
