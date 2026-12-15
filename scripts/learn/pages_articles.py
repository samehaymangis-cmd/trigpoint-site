# Articles: FAA Part 108 (BVLOS) status, and 3D Gaussian Splatting from drone photos.
# Facts read 2026-12-15. Part 108 is a PROPOSED rule: every rule detail is labelled as proposed.
C = '2026-12-15'

FR_NPRM = ('Federal Register — Normalizing UAS Beyond Visual Line of Sight Operations, proposed rule (7 August 2025)', 'https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations')
FR_REOPEN = ('Federal Register — Reopening of the comment period, closed 11 February 2026', 'https://www.federalregister.gov/documents/2026/01/28/2026-01644/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations-reopening-of-comment')
FAA_BV = ('FAA — Beyond visual line of sight (BVLOS) proposed rule', 'https://www.faa.gov/newsroom/beyond-visual-line-sight-bvlos')
FAA_FS = ('FAA — BVLOS proposed rule fact sheet (PDF)', 'https://www.faa.gov/newsroom/fact_sheets/Fact_Sheet_BVLOS.pdf')
AVWEB = ('AVweb — FAA misses congressional deadline for Part 108 rule (8 December 2026)', 'https://avweb.com/aviation-news/faa-misses-congressional-part-108-deadline/')

INRIA = ('Inria — 3D Gaussian Splatting for Real-Time Radiance Field Rendering (SIGGRAPH 2023)', 'https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/')
DJI_JUL26 = ('DJI Enterprise — DJI Terra update, July 2026', 'https://enterprise-insights.dji.com/blog/dji-terra-thermal-rolling-shutter-update-july-2026')
DL_TERRA = ('DroneLife — DJI Terra adds 3D Gaussian Splatting (18 July 2025)', 'https://dronelife.com/2025/07/18/dji-terra-3d-modeling-software-now-with-3d-gaussian-splatting-whats-that/')

REL_108 = ['drone-rules-usa', 'drone-practice-test', 'drone-gaussian-splatting', 'drone-rules-gulf', 'drone-rules-saudi-arabia']
REL_GS = ['gsd-calculator', 'drone-part-108-bvlos', 'drone-practice-test', 'land-area-calculator', 'drone-rules-saudi-arabia']

# ---------------- Part 108 ----------------
P108_EN = '''<p class="lp-note"><b>Status on 15 December 2026:</b> Part 108 is still a <b>proposed rule</b>. The final rule has been under White House review (OIRA) since 10 July 2026 and was not published by the 7 December 2026 deadline Congress set. Until it is final, BVLOS flights in the US still need a Part 107 waiver or another FAA approval.</p>
<h2>What is Part 108?</h2>
<p>Part 108 is the FAA's proposed rule for flying drones <b>beyond visual line of sight (BVLOS)</b> without a case-by-case waiver. The FAA published the proposal on 7 August 2025 (docket FAA-2025-1908). Comments closed on 6 October 2025, and the FAA reopened them for 14 days, to 11 February 2026, on ADS-B, electronic conspicuity and detect-and-avoid.</p>
<h2>Timeline</h2>
<ul><li><b>7 Aug 2025:</b> proposed rule published in the Federal Register.</li>
<li><b>6 Oct 2025:</b> first comment period closed.</li>
<li><b>28 Jan to 11 Feb 2026:</b> comments reopened on right-of-way and electronic conspicuity.</li>
<li><b>10 Jul 2026:</b> final rule sent to OIRA for review.</li>
<li><b>7 Dec 2026:</b> deadline under section 930 of the FAA Reauthorization Act of 2024 passed with no final rule (AVweb, 8 Dec 2026).</li></ul>
<h2>What the proposal says (may change in the final rule)</h2>
<ul><li><b>Permits and certificates:</b> lower-risk operations with a limited fleet, weight and scope would need an FAA <b>permit</b>; higher-risk operations would need an <b>operating certificate</b>.</li>
<li><b>Weight:</b> some aircraft could weigh up to <b>1,320 lb</b> including payload.</li>
<li><b>Altitude:</b> at or below <b>400 ft</b> above ground level, from pre-designated, access-controlled locations.</li>
<li><b>Over people:</b> five categories based on population density, with more limits as density rises; no flights over large open-air gatherings.</li>
<li><b>People:</b> an <b>operations supervisor</b> responsible for safety and security, and <b>flight coordinators</b> who oversee flights and step in when needed. Neither role would need an FAA airman or remote pilot certificate.</li>
<li><b>Right of way:</b> drones would yield to crewed aircraft broadcasting ADS-B, detect and avoid other cooperative aircraft, carry lighting and broadcast Remote ID.</li>
<li><b>Uses named by the FAA:</b> package delivery, agriculture, aerial surveying, civic interest (including public safety), recreation and flight testing.</li></ul>
<h2>What it means for surveyors and mappers</h2>
<p>Long corridor jobs, such as pipelines, roads and power lines, are the obvious winners if the final rule keeps permits for lower-risk operations: today each of them needs its own waiver. Until the final text is out, plan with Part 107 and a waiver, and keep your Part 107 certificate current.</p>
<p>Studying for Part 107? Try the <a href="/learn/en/drone-practice-test">free practice test</a> and read the <a href="/learn/en/drone-rules-usa">current FAA rules</a>.</p>
{{CTA}}'''

P108_AR = '''<p class="lp-note"><b>الوضع في 15 ديسمبر 2026:</b> Part 108 لسه <b>قاعدة مقترحة</b>. النسخة النهائية عند مكتب المراجعة في البيت الأبيض (OIRA) من 10 يوليو 2026، وما اتنشرتش قبل الموعد اللي حدده الكونغرس في 7 ديسمبر 2026. لحد ما تصدر، الطيران خارج مدى الرؤية في أمريكا محتاج استثناء (Waiver) على Part 107 أو موافقة تانية من FAA.</p>
<h2>يعني إيه Part 108؟</h2>
<p>Part 108 هي القاعدة اللي اقترحتها إدارة الطيران الفيدرالية الأمريكية FAA عشان الدرون يطير <b>خارج مدى الرؤية البصرية (BVLOS)</b> من غير استثناء لكل حالة. FAA نشرت المقترح في 7 أغسطس 2025 (الملف FAA-2025-1908). التعليقات قفلت 6 أكتوبر 2025، ورجعت FAA فتحتها 14 يوم لحد 11 فبراير 2026 عن ADS-B والظهور الإلكتروني وتفادي الاصطدام.</p>
<h2>التسلسل الزمني</h2>
<ul><li><b>7 أغسطس 2025:</b> نشر المقترح في السجل الفيدرالي.</li>
<li><b>6 أكتوبر 2025:</b> قفل أول فترة تعليقات.</li>
<li><b>28 يناير لحد 11 فبراير 2026:</b> إعادة فتح التعليقات عن أولوية المرور والظهور الإلكتروني.</li>
<li><b>10 يوليو 2026:</b> القاعدة النهائية اتبعتت لـ OIRA للمراجعة.</li>
<li><b>7 ديسمبر 2026:</b> عدّى الموعد اللي في المادة 930 من قانون إعادة تفويض FAA لسنة 2024 من غير قاعدة نهائية (AVweb، 8 ديسمبر 2026).</li></ul>
<h2>إيه اللي في المقترح (ممكن يتغير في النسخة النهائية)</h2>
<ul><li><b>تصريح أو شهادة:</b> التشغيل الأقل خطورة بأسطول ووزن ونطاق محدود يحتاج <b>تصريح (Permit)</b>، والأعلى خطورة يحتاج <b>شهادة تشغيل (Certificate)</b>.</li>
<li><b>الوزن:</b> بعض الطائرات ممكن توصل لـ <b>1,320 رطل</b> (حوالي 599 كجم) شاملة الحمولة.</li>
<li><b>الارتفاع:</b> <b>400 قدم</b> أو أقل فوق الأرض، من مواقع محددة ومتحكم في دخولها.</li>
<li><b>فوق الناس:</b> خمس فئات حسب الكثافة السكانية، والقيود بتزيد كل ما الكثافة تزيد، وممنوع فوق التجمعات الكبيرة في الأماكن المفتوحة.</li>
<li><b>الأفراد:</b> <b>مشرف عمليات</b> مسؤول عن السلامة والأمن، و<b>منسقو طيران</b> بيتابعوا الرحلات ويتدخلوا وقت اللزوم، والاتنين مش محتاجين شهادة طيار من FAA.</li>
<li><b>أولوية المرور:</b> الدرون يفسح الطريق لأي طائرة بطيار بتبث ADS-B، ويتفادى تلقائيًا الطائرات المتعاونة، وعليه إضاءة ويبث Remote ID.</li>
<li><b>الاستخدامات اللي ذكرتها FAA:</b> توصيل الطرود، الزراعة، المسح الجوي، الأغراض المدنية زي السلامة العامة، والترفيه، واختبارات الطيران.</li></ul>
<h2>يفرق إيه مع المساحين وشغل الخرايط؟</h2>
<p>المشاريع الطولية زي خطوط الأنابيب والطرق وخطوط الكهرباء هي الأكتر استفادة لو النسخة النهائية حافظت على فكرة التصريح للتشغيل الأقل خطورة، لأن كل مشروع منهم النهارده محتاج استثناء لوحده. لحد ما النص النهائي يطلع، خطط على Part 107 مع استثناء، وخلي شهادتك سارية.</p>
<p>بتذاكر لـ Part 107؟ جرّب <a href="/learn/ar/drone-practice-test">الاختبار التجريبي المجاني</a> واقرأ <a href="/learn/ar/drone-rules-usa">قوانين FAA الحالية</a>.</p>
{{CTA}}'''

FAQ_108 = {
'en': [('Is Part 108 in effect?', 'No. On 15 December 2026 Part 108 is still a proposed rule. The final rule has been under OIRA review since 10 July 2026 and missed the 7 December 2026 deadline.'),
       ('Can I fly BVLOS in the US today?', 'Only with an FAA approval such as a Part 107 waiver. Part 108 would remove the need for case-by-case waivers once it is final.'),
       ('Does Part 108 need a remote pilot certificate?', 'Under the proposal, the operations supervisor and flight coordinators would not need an FAA airman or remote pilot certificate. The final rule may differ.')],
'ar': [('هل Part 108 ساري دلوقتي؟', 'لا. في 15 ديسمبر 2026 Part 108 لسه مقترح. النسخة النهائية عند OIRA من 10 يوليو 2026 وعدّت موعد 7 ديسمبر 2026.'),
       ('أقدر أطير خارج مدى الرؤية في أمريكا النهارده؟', 'بس بموافقة من FAA زي استثناء Part 107. لما Part 108 يبقى نهائي، المفروض مش هتحتاج استثناء لكل حالة.'),
       ('Part 108 محتاج شهادة طيار درون؟', 'في المقترح، مشرف العمليات ومنسقو الطيران مش محتاجين شهادة طيار من FAA. النسخة النهائية ممكن تختلف.')],
}

SRC_108 = [FAA_FS, FAA_BV, FR_NPRM, FR_REOPEN, AVWEB]

# ---------------- Gaussian Splatting ----------------
GS_EN = '''<p><b>3D Gaussian Splatting (3DGS)</b> turns ordinary drone photos into a 3D scene you can fly through in real time, with fine detail such as leaves, wires, glass and shiny roofs that a classic mesh often smears.</p>
<h2>Where it comes from</h2>
<p>The method was published at SIGGRAPH 2023 by Kerbl, Kopanas, Leimkühler and Drettakis (Inria). It starts from the sparse points that camera calibration already produces, represents the scene as millions of small 3D Gaussians, optimises them against the photos, and renders new views in real time: the authors report 100 fps or more at 1080p.</p>
<h2>How it fits a drone workflow</h2>
<ol><li>Fly a normal mapping mission with good overlap, plus oblique passes around tall objects.</li>
<li>Align the photos as usual (structure from motion). The same camera positions and sparse points feed the splatting step.</li>
<li>Train the Gaussians, then export the scene for a viewer or a web map.</li></ol>
<p>Ground resolution still decides how much detail you get, so plan the flight height with the <a href="/learn/en/gsd-calculator">GSD calculator</a> first.</p>
<h2>Commercial support</h2>
<p>DJI Terra added 3DGS reconstruction in July 2025 (DroneLife, 18 July 2025). DJI's July 2026 update adds cluster computing for 3DGS, accepts visible-light and LiDAR point cloud tasks, and exports TerraGS, PLY and 3D Tiles, with an automatic orthophoto. Each processing node needs a Gaussian Splatting licence.</p>
<h2>Splats or mesh: which one for survey work?</h2>
<ul><li><b>Use splats for:</b> visual inspection, heritage, real estate, site presentations and digital twins people look at.</li>
<li><b>Keep the mesh, point cloud and orthophoto for:</b> measurements, volumes and CAD. We found no published accuracy figures from DJI for 3DGS, so check any measurement against ground control points before you rely on it.</li></ul>
{{CTA}}'''

GS_AR = '''<p><b>3D Gaussian Splatting (3DGS)</b> أو «التمثيل بالغاوسيات» بيحوّل صور الدرون العادية لمشهد ثلاثي الأبعاد تقدر تلف فيه في الوقت الحقيقي، وبيطلع تفاصيل زي ورق الشجر والأسلاك والزجاج والأسطح اللامعة اللي الـ Mesh التقليدي غالبًا بيبوّظها.</p>
<h2>الفكرة جت منين؟</h2>
<p>الطريقة اتنشرت في مؤتمر SIGGRAPH 2023 من Kerbl وKopanas وLeimkühler وDrettakis في معهد Inria. بتبدأ من النقاط اللي بتطلع أصلًا من معايرة الكاميرا، وتمثّل المشهد بملايين الغاوسيات الصغيرة ثلاثية الأبعاد، وتظبطها على الصور، وتعرض أي زاوية جديدة في الوقت الحقيقي: الباحثين بيقولوا 100 إطار في الثانية أو أكتر بدقة 1080p.</p>
<h2>إزاي تدخل في شغل الدرون؟</h2>
<ol><li>طير مهمة مسح عادية بتداخل كويس، وزوّد لفات مائلة حوالين المباني العالية.</li>
<li>اعمل محاذاة للصور زي العادي (Structure from Motion)، ونفس مواقع الكاميرا والنقاط بتدخل في خطوة الـ Splatting.</li>
<li>درّب الغاوسيات وبعدين صدّر المشهد لعارض ثلاثي الأبعاد أو خريطة على الويب.</li></ol>
<p>دقة الأرض (GSD) لسه هي اللي بتحدد التفاصيل، فاحسب ارتفاع الطيران الأول بـ <a href="/learn/ar/gsd-calculator">حاسبة GSD</a>.</p>
<h2>البرامج اللي بتدعمها</h2>
<p>DJI Terra ضاف إعادة البناء بـ 3DGS في يوليو 2025 (DroneLife، 18 يوليو 2025). وتحديث DJI في يوليو 2026 ضاف المعالجة على أكتر من جهاز (Cluster)، وبيقبل صور عادية وسحب نقاط LiDAR، وبيصدّر TerraGS وPLY و3D Tiles مع أورثوفوتو تلقائي. كل جهاز معالجة محتاج رخصة Gaussian Splatting.</p>
<h2>Splats ولا Mesh في شغل المساحة؟</h2>
<ul><li><b>استخدم الـ Splats في:</b> الفحص البصري، الآثار، العقارات، عرض المشاريع، والتوائم الرقمية اللي الناس بتتفرج عليها.</li>
<li><b>خليك على الـ Mesh وسحابة النقاط والأورثوفوتو في:</b> القياسات والحجوم وملفات CAD. ما لقيناش أرقام دقة منشورة من DJI للـ 3DGS، فراجع أي قياس على نقاط تحكم أرضية قبل ما تعتمد عليه.</li></ul>
{{CTA}}'''

FAQ_GS = {
'en': [('Can I measure on a Gaussian Splatting model?', 'Treat it as a visual model. We found no published accuracy figures from DJI for 3DGS, so check any measurement against ground control points, and use the mesh, point cloud or orthophoto for survey deliverables.'),
       ('Which software makes Gaussian splats from drone photos?', 'DJI Terra supports 3DGS reconstruction since July 2025 and exports TerraGS, PLY and 3D Tiles. The original research code is from Inria (SIGGRAPH 2023).')],
'ar': [('أقدر أقيس على موديل Gaussian Splatting؟', 'اعتبره موديل للعرض. ما لقيناش أرقام دقة منشورة من DJI للـ 3DGS، فراجع أي قياس على نقاط تحكم أرضية، واستخدم الـ Mesh أو سحابة النقاط أو الأورثوفوتو في تسليمات المساحة.'),
       ('إيه البرامج اللي بتعمل Gaussian Splatting من صور الدرون؟', 'DJI Terra بيدعم 3DGS من يوليو 2025 وبيصدّر TerraGS وPLY و3D Tiles. والكود البحثي الأصلي من Inria (SIGGRAPH 2023).')],
}

SRC_GS = [INRIA, DJI_JUL26, DL_TERRA]

PAGES = {
'drone-part-108-bvlos': {
    'en': dict(title='FAA Part 108 BVLOS rule: status and what it proposes (Dec 2026)', crumb='Part 108 BVLOS',
               desc='Is Part 108 final? Status on 15 Dec 2026, timeline, and what the FAA proposed: permits vs certificates, 1,320 lb, 400 ft, operations supervisor, ADS-B right of way.',
               h1='Part 108: the FAA BVLOS rule, status and proposal', eyebrow='FAA · Proposed 14 CFR Part 108',
               lead='Still not final after the December 2026 deadline. Here is where it stands and what the proposal would change.',
               body=P108_EN, faq=FAQ_108['en'], app='waypoint', checked=C, sources=SRC_108, related=REL_108, img='/assets/share/us-drone.jpg'),
    'ar': dict(title='Part 108 للطيران خارج مدى الرؤية BVLOS: آخر الأخبار وإيه اللي فيه (ديسمبر 2026)', crumb='Part 108 BVLOS',
               desc='هل صدرت Part 108؟ الوضع في 15 ديسمبر 2026، التسلسل الزمني، وإيه اللي اقترحته FAA: تصريح أو شهادة، 1,320 رطل، 400 قدم، مشرف العمليات، وأولوية ADS-B.',
               h1='Part 108: قاعدة FAA للطيران خارج مدى الرؤية', eyebrow='FAA · مقترح Part 108',
               lead='لسه ما صدرتش بعد موعد ديسمبر 2026. هنا آخر وضع وإيه اللي المقترح هيغيره.',
               body=P108_AR, faq=FAQ_108['ar'], app='waypoint', checked=C, sources=SRC_108, related=REL_108, img='/assets/share/us-drone.jpg'),
},
'drone-gaussian-splatting': {
    'en': dict(title='Gaussian Splatting from drone photos: workflow, DJI Terra and limits', crumb='Gaussian Splatting',
               desc='What 3D Gaussian Splatting is, how to make splats from drone photos, what DJI Terra exports (TerraGS, PLY, 3D Tiles), and when to keep the mesh for survey measurements.',
               h1='3D Gaussian Splatting from drone photos', eyebrow='3DGS · Drone mapping',
               lead='Photo-real 3D from a normal mapping flight, and why it does not replace your mesh for measurements yet.',
               body=GS_EN, faq=FAQ_GS['en'], app='waypoint', checked=C, sources=SRC_GS, related=REL_GS, img='/assets/share/us-drone.jpg'),
    'ar': dict(title='Gaussian Splatting من صور الدرون: الطريقة وDJI Terra والحدود', crumb='Gaussian Splatting',
               desc='يعني إيه 3D Gaussian Splatting، إزاي تعمله من صور الدرون، DJI Terra بيصدّر إيه (TerraGS وPLY و3D Tiles)، وإمتى تفضل على الـ Mesh في قياسات المساحة.',
               h1='3D Gaussian Splatting من صور الدرون', eyebrow='3DGS · مسح بالدرون',
               lead='موديل ثلاثي الأبعاد واقعي من رحلة مسح عادية، وليه لسه ما يغنيش عن الـ Mesh في القياس.',
               body=GS_AR, faq=FAQ_GS['ar'], app='waypoint', checked=C, sources=SRC_GS, related=REL_GS, img='/assets/share/sa-drone.jpg'),
},
}
