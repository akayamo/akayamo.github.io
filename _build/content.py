# -*- coding: utf-8 -*-
# All page texts. Edit here, then run: python3 _build/build.py
EMAIL = "akayamocom@gmail.com"
DATE = {"en": "17 December 2026", "fr": "17 décembre 2026", "ar": "17 ديسمبر 2026"}

UI = {
 "en": {"dir": "ltr", "home": "Home", "privacy": "Privacy", "support": "Support", "terms": "Terms",
        "updated": "Last updated", "apps": "Our apps", "more": "Learn more", "soon": "Coming soon to Google Play and the App Store.",
        "dev": "Developed by Akayamo", "rights": "All rights reserved", "donate": "Donate"},
 "fr": {"dir": "ltr", "home": "Accueil", "privacy": "Confidentialité", "support": "Assistance", "terms": "Conditions",
        "updated": "Dernière mise à jour", "apps": "Nos applications", "more": "En savoir plus", "soon": "Bientôt sur Google Play et l’App Store.",
        "dev": "Développé par Akayamo", "rights": "Tous droits réservés", "donate": "Faire un don"},
 "ar": {"dir": "rtl", "home": "الرئيسية", "privacy": "الخصوصية", "support": "الدعم", "terms": "الشروط",
        "updated": "آخر تحديث", "apps": "تطبيقاتنا", "more": "اعرف المزيد", "soon": "قريباً على Google Play وApp Store.",
        "dev": "تطوير Akayamo", "rights": "جميع الحقوق محفوظة", "donate": "تبرّع"},
}

AKAYAMO = {
 "en": {"title": "Akayamo", "tag": "Useful apps, made with care. No ads, no account, no tracking.",
        "about": "Akayamo is an independent developer of mobile apps for Android and iPhone. Each app has its own pages here: presentation, privacy policy, support and terms of use.",
        "contact": f"Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"},
 "fr": {"title": "Akayamo", "tag": "Des applications utiles, faites avec soin. Sans publicité, sans compte, sans traçage.",
        "about": "Akayamo est un développeur indépendant d’applications mobiles pour Android et iPhone. Chaque application a ici ses propres pages : présentation, politique de confidentialité, assistance et conditions d’utilisation.",
        "contact": f"Contact : <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"},
 "ar": {"title": "Akayamo", "tag": "تطبيقات نافعة مصنوعة بعناية. بلا إعلانات ولا حساب ولا تتبّع.",
        "about": "Akayamo مطوّر مستقل لتطبيقات الهاتف على Android وiPhone. لكل تطبيق هنا صفحاته الخاصة: التعريف، وسياسة الخصوصية، والدعم، وشروط الاستخدام.",
        "contact": f"للتواصل: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"},
}

ASIL = {
 "en": {
  "name": "Asil", "full": "Asil: Prayer Times & Qibla",
  "tag": "Prayer times, Qibla, Qur’an and adhkar, for every school of thought.",
  "badges": ["Free", "No ads", "No account", "Works offline"],
  "intro": "Asil brings together in one calm, careful app what a Muslim needs every day: accurate prayer times with the adhan, the Qibla, the Mushaf, adhkar and duas, and clear guides for worship, across the schools of thought. Everything is computed on your phone, and your data stays there.",
  "feat_h": "What you will find in Asil",
  "features": [
   ('Prayer times', '26 calculation methods, chosen automatically for your country, Hanafi or majority Asr, and each prayer adjustable minute by minute.'),
   ('Adhan', 'Several muezzin voices and a special Fajr adhan, shown full screen on the lock screen, with the duas after the adhan.'),
   ('Adhan check', 'Tells you what is blocking the adhan on your phone (notifications, alarms, battery saving, Do Not Disturb) and how to fix it.'),
   ('Reminders and silent mode', 'A reminder before each prayer, and the phone put on silent during the prayer if you wish.'),
   ('Live countdown', 'The time left to the next prayer, to the second, on the home screen.'),
   ('Monthly timetable', 'The prayer times of the whole month, to view or save as a PDF.'),
   ('Prayer tracker', 'Mark each prayer as prayed, in congregation or at the mosque, with joining of prayers for travellers.'),
   ('Travel advice', 'When you are away from home, Asil reminds you of shortening and joining prayers according to the schools.'),
   ('Qibla', 'Compass and map toward the Kaaba, worked out on the phone.'),
   ('The Mushaf', 'The Qur’an in its page layout, in several riwayat: Hafs, Warsh and others.'),
   ('Qur’an translations', 'Translations in many languages and word-by-word meaning.'),
   ('Tafsir', 'Several tafsir books in Arabic and other languages, verse by verse.'),
   ('Tajweed', 'Tajweed colours with their key.'),
   ('Bookmarks and khatma', 'Save your place, and a khatma plan that counts your daily portion.'),
   ('Adhkar', 'Morning and evening, after prayer, before sleep and many more, with counters, reminders and Hisn al-Muslim.'),
   ('Duas', 'The Rabbana duas of the Qur’an and duas for every occasion.'),
   ('Hadith', 'Hadith collections with search, favourites and your own list of short hadith to learn.'),
   ('The 99 Names of Allah', 'Each Name with its meaning, on beautiful cards.'),
   ('Stories of the prophets', 'The prophets’ stories in 27 languages, chapter by chapter.'),
   ('Wudu and prayer guide', 'Step by step with pictures, and the differences between the schools of thought.'),
   ('Hajj and Umrah', 'The rites day by day, the duas, the miqat and the holy places with photos.'),
   ('Fasting and Ramadan', 'Your fasting plan, voluntary fasts, and suhoor and iftar times.'),
   ('Hijri calendar', 'The year month by month, the Islamic occasions, every Arabic naming of the months, and moon-sighting confirmation.'),
   ('Date converter', 'From Hijri to Gregorian and back.'),
   ('Zakat', 'A clear guide and a calculator using today’s gold and silver prices.'),
   ('Nearby mosques', 'A built-in atlas of about 130,000 mosques that works offline, on a map, completed by OpenStreetMap.'),
   ('Tasbih', 'A counter for dhikr, which can also count with the volume keys.'),
   ('Menstruation mode', 'Pauses prayer reminders and tracking during menstruation, with its guide.'),
   ('Widgets', '8 home-screen widgets: next prayer, the day, Hijri date, fasting, tasbih, mosque, adhkar and more, plus a quick settings tile.'),
   ('Looks and seasons', 'Several looks for the app, and themes that change by themselves for Ramadan, the Eids and other blessed days.'),
   ('36 languages', 'Change the language from any page and stay on the same page.'),
   ('Text size', 'One text size for the Qur’an, adhkar, hadith and stories, easy to enlarge.'),
   ('Backup and restore', 'Save your data to a file and restore it on a new phone, Android or iPhone.'),
  ],
  "priv_h": "Private by design",
  "priv": "No account, no advertising, no analytics. Prayer times and the Qibla are computed on your phone, and your settings and prayer log never leave it.",
 },
 "fr": {
  "name": "Asil", "full": "Asil : Horaires de prière & Qibla",
  "tag": "Horaires de prière, qibla, Coran et adhkar, pour toutes les écoles.",
  "badges": ["Gratuit", "Sans pub", "Sans compte", "Hors ligne"],
  "intro": "Asil réunit dans une application sobre et soignée ce dont un musulman a besoin chaque jour : des horaires de prière précis avec l’adhan, la qibla, le Mushaf, les adhkar et les invocations, et des guides clairs pour l’adoration, selon les différentes écoles. Tout est calculé sur votre téléphone, et vos données y restent.",
  "feat_h": "Ce que vous trouverez dans Asil",
  "features": [
   ('Horaires de prière', '26 méthodes de calcul, choisies automatiquement selon votre pays, Asr hanafite ou majoritaire, et chaque prière réglable à la minute.'),
   ('Adhan', 'Plusieurs voix de muezzins et un adhan spécial pour Fajr, affiché en plein écran sur l’écran verrouillé, avec les invocations après l’adhan.'),
   ('Vérification de l’adhan', 'Indique ce qui bloque l’adhan sur votre téléphone (notifications, alarmes, économie de batterie, Ne pas déranger) et comment le corriger.'),
   ('Rappels et mode silencieux', 'Un rappel avant chaque prière, et le téléphone en silencieux pendant la prière si vous le souhaitez.'),
   ('Compte à rebours', 'Le temps restant avant la prochaine prière, à la seconde, sur l’écran d’accueil.'),
   ('Horaires du mois', 'Les horaires de tout le mois, à consulter ou enregistrer en PDF.'),
   ('Suivi des prières', 'Marquez chaque prière comme accomplie, en groupe ou à la mosquée, avec le regroupement des prières pour le voyageur.'),
   ('Conseils de voyage', 'Loin de chez vous, Asil vous rappelle le raccourcissement et le regroupement des prières selon les écoles.'),
   ('Qibla', 'Boussole et carte vers la Kaaba, calculées sur le téléphone.'),
   ('Le Mushaf', 'Le Coran dans sa mise en page, en plusieurs lectures : Hafs, Warsh et d’autres.'),
   ('Traductions du Coran', 'Des traductions dans de nombreuses langues et le sens mot à mot.'),
   ('Tafsir', 'Plusieurs livres de tafsir en arabe et dans d’autres langues, verset par verset.'),
   ('Tajwid', 'Les couleurs du tajwid avec leur légende.'),
   ('Signets et khatma', 'Gardez votre page, et un plan de khatma qui compte votre part du jour.'),
   ('Adhkar', 'Matin et soir, après la prière, avant le sommeil et bien d’autres, avec compteurs, rappels et Hisn al-Muslim.'),
   ('Invocations', 'Les invocations « Rabbana » du Coran et des invocations pour chaque occasion.'),
   ('Hadith', 'Recueils de hadiths avec recherche, favoris et votre propre liste de hadiths courts à apprendre.'),
   ('Les 99 Noms d’Allah', 'Chaque Nom avec son sens, sur de belles cartes.'),
   ('Histoires des prophètes', 'Les histoires des prophètes en 27 langues, chapitre par chapitre.'),
   ('Guide des ablutions et de la prière', 'Pas à pas en images, avec les différences entre les écoles.'),
   ('Hajj et Omra', 'Les rites jour par jour, les invocations, les miqat et les lieux saints en photos.'),
   ('Jeûne et Ramadan', 'Votre plan de jeûne, les jeûnes surérogatoires, et les heures du suhour et de l’iftar.'),
   ('Calendrier hégirien', 'L’année mois par mois, les fêtes islamiques, tous les noms arabes des mois, et la confirmation du croissant.'),
   ('Convertisseur de dates', 'De l’hégirien au grégorien et inversement.'),
   ('Zakat', 'Un guide clair et un calculateur au cours du jour de l’or et de l’argent.'),
   ('Mosquées à proximité', 'Un atlas intégré d’environ 130 000 mosquées, hors ligne, sur une carte, complété par OpenStreetMap.'),
   ('Tasbih', 'Un compteur de dhikr, qui peut aussi compter avec les touches de volume.'),
   ('Mode menstrues', 'Met en pause les rappels et le suivi des prières pendant les menstrues, avec son guide.'),
   ('Widgets', '8 widgets d’écran d’accueil : prochaine prière, la journée, date hégirienne, jeûne, tasbih, mosquée, adhkar et plus, et une tuile de réglages rapides.'),
   ('Thèmes et saisons', 'Plusieurs apparences, et des thèmes qui changent d’eux-mêmes pour le Ramadan, les Aïds et les autres jours bénis.'),
   ('36 langues', 'Changez de langue depuis n’importe quelle page en restant sur la même page.'),
   ('Taille du texte', 'Une même taille de texte pour le Coran, les adhkar, les hadiths et les histoires, facile à agrandir.'),
   ('Sauvegarde et restauration', 'Enregistrez vos données dans un fichier et restaurez-les sur un nouveau téléphone, Android ou iPhone.'),
  ],
  "priv_h": "Confidentialité par conception",
  "priv": "Ni compte, ni publicité, ni statistiques. Les horaires et la qibla sont calculés sur votre téléphone, et vos réglages et votre suivi des prières ne le quittent jamais.",
 },
 "ar": {
  "name": "أصيل", "full": "أصيل: مواقيت الصلاة والقبلة",
  "tag": "مواقيت الصلاة والقبلة والقرآن والأذكار، على جميع المذاهب.",
  "badges": ["مجاني", "بلا إعلانات", "بلا حساب", "يعمل دون إنترنت"],
  "intro": "يجمع «أصيل» في تطبيق هادئ ومتقن ما يحتاجه المسلم كل يوم: مواقيت صلاة دقيقة مع الأذان، والقبلة، والمصحف، والأذكار والأدعية، وأدلة واضحة للعبادات على مختلف المذاهب. كل شيء يُحسب على هاتفك، وبياناتك تبقى فيه.",
  "feat_h": "ماذا تجد في أصيل",
  "features": [
   ('مواقيت الصلاة', '26 طريقة حساب تُختار تلقائياً حسب بلدك، وعصر حنفي أو الجمهور، وضبط كل صلاة بالدقيقة.'),
   ('الأذان', 'أصوات عدة مؤذنين وأذان خاص للفجر، يظهر بملء الشاشة على الهاتف المقفل، مع أدعية ما بعد الأذان.'),
   ('فحص الأذان', 'يبيّن لك ما يمنع الأذان في هاتفك (الإشعارات، المنبهات، توفير البطارية، عدم الإزعاج) وطريقة إصلاحه.'),
   ('التذكير والوضع الصامت', 'تذكير قبل كل صلاة، وتحويل الهاتف إلى الصامت أثناء الصلاة إن شئت.'),
   ('العدّ التنازلي', 'الوقت المتبقي للصلاة القادمة بالثانية في الصفحة الرئيسية.'),
   ('إمساكية الشهر', 'مواقيت الشهر كاملاً للعرض أو الحفظ بصيغة PDF.'),
   ('متابعة الصلوات', 'سجّل كل صلاة: أُدّيت، في جماعة أو في المسجد، مع الجمع للمسافر.'),
   ('نصائح السفر', 'إذا كنت بعيداً عن بلدك يذكّرك أصيل بالقصر والجمع حسب المذاهب.'),
   ('القبلة', 'بوصلة وخريطة نحو الكعبة، تُحسب على الهاتف.'),
   ('المصحف', 'القرآن بترتيب صفحات المصحف، بعدة روايات: حفص وورش وغيرهما.'),
   ('ترجمات القرآن', 'ترجمات بلغات كثيرة ومعاني الكلمات كلمة كلمة.'),
   ('التفسير', 'عدة كتب تفسير بالعربية وبلغات أخرى، آية آية.'),
   ('التجويد', 'ألوان التجويد مع دليلها.'),
   ('العلامات والختمة', 'احفظ موضع قراءتك، وخطة ختمة تحسب وردك اليومي.'),
   ('الأذكار', 'أذكار الصباح والمساء وبعد الصلاة وقبل النوم وغيرها كثير، مع العدّاد والتذكير وحصن المسلم.'),
   ('الأدعية', 'أدعية «ربنا» من القرآن وأدعية لكل مناسبة.'),
   ('الحديث', 'كتب الحديث مع البحث والمفضلة، وقائمتك الخاصة من الأحاديث القصيرة للحفظ.'),
   ('أسماء الله الحسنى', 'كل اسم مع معناه، في بطاقات جميلة.'),
   ('قصص الأنبياء', 'قصص الأنبياء بـ27 لغة، فصلاً فصلاً.'),
   ('دليل الوضوء والصلاة', 'خطوة بخطوة بالصور، مع بيان الخلاف بين المذاهب.'),
   ('الحج والعمرة', 'المناسك يوماً بيوم، والأدعية، والمواقيت، والأماكن المقدسة بالصور.'),
   ('الصيام ورمضان', 'خطة صيامك، وصيام التطوع، وأوقات السحور والإفطار.'),
   ('التقويم الهجري', 'السنة شهراً شهراً، والمناسبات الإسلامية، وكل تسميات الأشهر العربية، وتأكيد رؤية الهلال.'),
   ('محوّل التاريخ', 'من الهجري إلى الميلادي وبالعكس.'),
   ('الزكاة', 'دليل واضح وحاسبة بسعر الذهب والفضة لليوم.'),
   ('المساجد القريبة', 'أطلس مدمج لنحو 130 ألف مسجد يعمل دون إنترنت، على خريطة، تكمّله بيانات OpenStreetMap.'),
   ('التسبيح', 'عدّاد للذكر، يعدّ أيضاً بأزرار الصوت.'),
   ('وضع الحيض', 'يوقف تذكير الصلوات ومتابعتها أثناء الحيض، مع دليله.'),
   ('الودجات', '8 ودجات للشاشة الرئيسية: الصلاة القادمة، اليوم، التاريخ الهجري، الصيام، التسبيح، المسجد، الأذكار وغيرها، مع زر في الإعدادات السريعة.'),
   ('المظاهر والمواسم', 'عدة مظاهر للتطبيق، وثيمات تتغير وحدها في رمضان والعيدين وسائر الأيام المباركة.'),
   ('36 لغة', 'غيّر اللغة من أي صفحة وابقَ في الصفحة نفسها.'),
   ('حجم الخط', 'حجم خط موحّد للقرآن والأذكار والحديث والقصص، يسهل تكبيره.'),
   ('النسخ الاحتياطي والاسترجاع', 'احفظ بياناتك في ملف واسترجعها على هاتف جديد، أندرويد أو آيفون.'),
  ],
  "priv_h": "الخصوصية في أساس التصميم",
  "priv": "لا حساب ولا إعلانات ولا إحصاءات. تُحسب المواقيت والقبلة على هاتفك، وإعداداتك وسجل صلواتك لا يغادرانه أبداً.",
 },
}

# Privacy policy: list of (heading, [paragraphs]). Facts checked against the app code (v1.1.1).
PRIVACY = {
 "en": ("Privacy Policy", [
  ("In short", [
   "Asil does not collect any personal data. There is no account, no advertising, no analytics and no tracking, and Akayamo runs no server for the app. We cannot see who uses Asil or how."]),
  ("Data kept on your phone", [
   "Your settings, prayer log, bookmarks, reading places, khatma, fasting plan, menstruation mode, favourites and notes are stored only on your phone. They are never sent to us or to anyone else."]),
  ("Location", [
   "Location access is optional. If you allow it, your position is used on the phone itself to find your city in the list of places built into the app, to compute prayer times and to show the Qibla. You can also choose your city by hand and never grant location access."]),
  ("When the app goes online", [
   "Most of Asil works offline. It connects to the internet only when you use these features:",
   "<ul><li><b>Nearby mosques:</b> the app sends a position rounded to about 110 metres to public OpenStreetMap services (Overpass API servers and Photon by Komoot) to find mosques around it. The atlas built into the app works without any connection.</li>"
   "<li><b>Maps:</b> map images are downloaded from OpenStreetMap on Android and from Apple Maps on iPhone, for the area shown on screen.</li>"
   "<li><b>Zakat prices:</b> today’s gold and silver prices are downloaded from a public exchange-rate file (currency-api, served by jsDelivr and Cloudflare). Only the currency you chose is requested; no position is sent.</li>"
   "<li><b>New version check:</b> when Asil opens, it asks Google Play (Android) or the App Store (iPhone) whether a newer version exists, and reads a small public file on this site (akayamo.github.io/asil/update.json). Nothing about you is sent.</li>"
   "<li><b>Tips:</b> the donate button in the app opens the payment sheet of Google Play (Android) or the App Store (iPhone).</li></ul>",
   "Like any internet request, these services see your IP address. No name, identifier or other personal data is sent. Their own privacy policies apply."]),
  ("Notifications", [
   "The adhan and reminders are scheduled on the phone itself. No notification goes through a server."]),
  ("Backups", [
   "A backup is a file you save yourself, wherever you choose. Asil never uploads it. Your phone’s own system backup (Google or iCloud) may include the app’s data in your personal account, as for any app."]),
  ("Donations", [
   "Donations are voluntary and unlock nothing. In the app they are paid through Google Play or the App Store; on this website, through Ko-fi. Asil and Akayamo receive no card or bank details, and those services’ own privacy policies apply."]),
  ("Permissions", [
   "<ul><li><b>Location (optional):</b> your city and the Qibla, on the phone only.</li>"
   "<li><b>Notifications:</b> the adhan and reminders.</li>"
   "<li><b>Exact alarms and full screen:</b> so the adhan sounds on time, even when the phone is locked.</li>"
   "<li><b>Start at boot:</b> sets the alarms again after the phone restarts.</li>"
   "<li><b>Internet:</b> only for the features listed above.</li></ul>"]),
  ("Children", [
   "Asil collects no data from anyone, children included."]),
  ("Deleting your data", [
   "Since everything is on your phone, you are in full control: clear the app’s data or uninstall it to erase everything. Nothing is kept anywhere else."]),
  ("Changes", [
   "If this policy changes, the new version will be published on this page with its date."]),
  ("Contact", [
   f"Akayamo, <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
 "fr": ("Politique de confidentialité", [
  ("En bref", [
   "Asil ne collecte aucune donnée personnelle. Ni compte, ni publicité, ni statistiques, ni traçage, et Akayamo n’exploite aucun serveur pour l’application. Nous ne pouvons pas savoir qui utilise Asil ni comment."]),
  ("Données conservées sur votre téléphone", [
   "Vos réglages, votre suivi des prières, vos signets, pages de lecture, khatma, plan de jeûne, mode menstrues, favoris et notes sont enregistrés uniquement sur votre téléphone. Ils ne sont jamais envoyés, ni à nous ni à personne."]),
  ("Localisation", [
   "L’accès à la position est facultatif. Si vous l’autorisez, votre position sert, sur le téléphone même, à trouver votre ville dans la liste de lieux intégrée à l’application, à calculer les horaires et à afficher la qibla. Vous pouvez aussi choisir votre ville à la main sans jamais autoriser la localisation."]),
  ("Quand l’application utilise internet", [
   "Asil fonctionne en grande partie hors ligne. Il ne se connecte à internet que lorsque vous utilisez ces fonctions :",
   "<ul><li><b>Mosquées à proximité :</b> l’application envoie une position arrondie à environ 110 mètres aux services publics d’OpenStreetMap (serveurs Overpass API et Photon de Komoot) pour trouver les mosquées alentour. L’atlas intégré fonctionne sans connexion.</li>"
   "<li><b>Cartes :</b> les images de carte sont téléchargées depuis OpenStreetMap sur Android et Apple Plans sur iPhone, pour la zone affichée.</li>"
   "<li><b>Cours de la zakat :</b> le cours du jour de l’or et de l’argent est téléchargé depuis un fichier public de taux de change (currency-api, servi par jsDelivr et Cloudflare). Seule la devise choisie est demandée ; aucune position n’est envoyée.</li>"
   "<li><b>Nouvelle version :</b> à l’ouverture, Asil demande à Google Play (Android) ou à l’App Store (iPhone) s’il existe une version plus récente, et lit un petit fichier public de ce site (akayamo.github.io/asil/update.json). Rien vous concernant n’est envoyé.</li>"
   "<li><b>Dons :</b> le bouton de don de l’application ouvre la fenêtre de paiement de Google Play (Android) ou de l’App Store (iPhone).</li></ul>",
   "Comme pour toute requête internet, ces services voient votre adresse IP. Aucun nom, identifiant ou autre donnée personnelle n’est envoyé. Leurs propres politiques de confidentialité s’appliquent."]),
  ("Notifications", [
   "L’adhan et les rappels sont programmés sur le téléphone lui-même. Aucune notification ne passe par un serveur."]),
  ("Sauvegardes", [
   "Une sauvegarde est un fichier que vous enregistrez vous-même, où vous voulez. Asil ne l’envoie jamais. La sauvegarde système de votre téléphone (Google ou iCloud) peut inclure les données de l’application dans votre compte personnel, comme pour toute application."]),
  ("Dons", [
   "Les dons sont volontaires et ne débloquent rien. Dans l’application, ils sont payés via Google Play ou l’App Store ; sur ce site, via Ko-fi. Asil et Akayamo ne reçoivent aucune donnée bancaire, et les politiques de confidentialité de ces services s’appliquent."]),
  ("Autorisations", [
   "<ul><li><b>Localisation (facultative) :</b> votre ville et la qibla, sur le téléphone uniquement.</li>"
   "<li><b>Notifications :</b> l’adhan et les rappels.</li>"
   "<li><b>Alarmes exactes et plein écran :</b> pour que l’adhan sonne à l’heure, même téléphone verrouillé.</li>"
   "<li><b>Lancement au démarrage :</b> reprogramme les alarmes après un redémarrage.</li>"
   "<li><b>Internet :</b> uniquement pour les fonctions citées plus haut.</li></ul>"]),
  ("Enfants", [
   "Asil ne collecte aucune donnée, de personne, enfants compris."]),
  ("Supprimer vos données", [
   "Tout étant sur votre téléphone, vous en gardez le contrôle : videz les données de l’application ou désinstallez-la pour tout effacer. Rien n’est conservé ailleurs."]),
  ("Modifications", [
   "Si cette politique change, la nouvelle version sera publiée sur cette page avec sa date."]),
  ("Contact", [
   f"Akayamo, <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
 "ar": ("سياسة الخصوصية", [
  ("باختصار", [
   "لا يجمع «أصيل» أي بيانات شخصية. لا حساب ولا إعلانات ولا إحصاءات ولا تتبّع، ولا تشغّل Akayamo أي خادم للتطبيق. لا يمكننا أن نعرف من يستعمل أصيل ولا كيف يستعمله."]),
  ("البيانات المحفوظة على هاتفك", [
   "إعداداتك وسجل صلواتك وعلاماتك ومواضع قراءتك والختمة وخطة الصيام ووضع الحيض والمفضلة والملاحظات تُحفظ على هاتفك فقط، ولا تُرسل إلينا ولا إلى أي جهة."]),
  ("الموقع", [
   "الإذن بالموقع اختياري. إن سمحت به، يُستعمل موقعك على الهاتف نفسه لتحديد مدينتك من قائمة الأماكن المضمّنة في التطبيق، ولحساب المواقيت وإظهار القبلة. ويمكنك اختيار مدينتك يدوياً دون أن تمنح إذن الموقع أبداً."]),
  ("متى يتصل التطبيق بالإنترنت", [
   "يعمل أكثر «أصيل» دون إنترنت، ولا يتصل بها إلا عند استعمال هذه الميزات:",
   "<ul><li><b>المساجد القريبة:</b> يرسل التطبيق موقعاً مقرّباً إلى نحو 110 أمتار إلى خدمات OpenStreetMap العامة (خوادم Overpass API وخدمة Photon من Komoot) للبحث عن المساجد حوله. أما الأطلس المدمج في التطبيق فيعمل دون اتصال.</li>"
   "<li><b>الخرائط:</b> تُنزَّل صور الخريطة من OpenStreetMap على Android ومن Apple Maps على iPhone، للمنطقة المعروضة على الشاشة.</li>"
   "<li><b>أسعار الزكاة:</b> يُنزَّل سعر الذهب والفضة لليوم من ملف عام لأسعار الصرف (currency-api عبر jsDelivr وCloudflare). يُطلب فقط سعر العملة التي اخترتها، ولا يُرسل أي موقع.</li>"
   "<li><b>التحقق من وجود نسخة جديدة:</b> عند فتح أصيل يسأل Google Play (أندرويد) أو App Store (آيفون) عن وجود نسخة أحدث، ويقرأ ملفًا عامًا صغيرًا على هذا الموقع (akayamo.github.io/asil/update.json). لا يُرسل أي شيء عنك.</li>"
   "<li><b>التبرع:</b> زر التبرع في التطبيق يفتح نافذة الدفع الخاصة بـ Google Play (أندرويد) أو App Store (آيفون).</li></ul>",
   "كما في أي اتصال بالإنترنت، ترى هذه الخدمات عنوان IP الخاص بك. لا يُرسل أي اسم أو معرّف أو بيان شخصي آخر، وتسري عليها سياسات الخصوصية الخاصة بها."]),
  ("الإشعارات", [
   "الأذان والتذكيرات مبرمجة على الهاتف نفسه، ولا يمر أي إشعار عبر خادم."]),
  ("النسخ الاحتياطي", [
   "النسخة الاحتياطية ملف تحفظه بنفسك حيث تشاء، ولا يرفعه أصيل إلى أي مكان. وقد يشمل النسخ الاحتياطي التلقائي لنظام هاتفك (Google أو iCloud) بيانات التطبيق في حسابك الشخصي، كما في أي تطبيق."]),
  ("التبرعات", [
   "التبرعات اختيارية ولا تفتح أي ميزة. داخل التطبيق تتم عبر Google Play أو App Store، وعلى هذا الموقع عبر Ko-fi. لا يصل إلى أصيل ولا إلى Akayamo أي بيان بنكي أو بيانات بطاقة، وتسري سياسات الخصوصية الخاصة بتلك الخدمات."]),
  ("الأذونات", [
   "<ul><li><b>الموقع (اختياري):</b> لتحديد مدينتك والقبلة، على الهاتف فقط.</li>"
   "<li><b>الإشعارات:</b> الأذان والتذكيرات.</li>"
   "<li><b>المنبهات الدقيقة والشاشة الكاملة:</b> ليُرفع الأذان في وقته ولو كان الهاتف مقفلاً.</li>"
   "<li><b>التشغيل عند الإقلاع:</b> لإعادة ضبط المنبهات بعد إعادة تشغيل الهاتف.</li>"
   "<li><b>الإنترنت:</b> للميزات المذكورة أعلاه فقط.</li></ul>"]),
  ("الأطفال", [
   "لا يجمع أصيل أي بيانات من أي أحد، ومنهم الأطفال."]),
  ("حذف بياناتك", [
   "بما أن كل شيء على هاتفك فأنت المتحكم الوحيد: امسح بيانات التطبيق أو أزل تثبيته لمحو كل شيء. لا يُحفظ شيء في أي مكان آخر."]),
  ("التغييرات", [
   "إن تغيّرت هذه السياسة نُشرت النسخة الجديدة في هذه الصفحة مع تاريخها."]),
  ("التواصل", [
   f"Akayamo، <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
}

SUPPORT = {
 "en": ("Support", [
  ("Contact us", [
   f"A question, a suggestion or a mistake in a text? Write to <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.",
   "Please mention your phone model, its system version and the app version (shown in Asil under About). We reply as soon as we can."]),
  ("The adhan did not sound. What can I do?", ["Open Settings: the adhan check there shows what the phone is blocking (notifications, alarms, battery saving, Do Not Disturb) and how to fix it."]),
  ("The times differ from my mosque.", ["In Settings, choose the calculation method and the Asr school used in your country, then adjust any prayer by a few minutes if needed."]),
  ("The Qibla looks wrong.", ["Move away from metal and magnets, calibrate the compass by drawing a figure 8 with the phone, and hold it flat."]),
  ("How do I change the language?", ["Tap the globe at the top of any page. You stay on the same page."]),
  ("Does Asil need the internet?", ["No. Everything works offline except the live search for nearby mosques, the maps and the Zakat gold and silver prices."]),
  ("How do I move my data to a new phone?", ["In Settings › Backup, save a file, copy it to the new phone and restore it there."]),
 ]),
 "fr": ("Assistance", [
  ("Nous contacter", [
   f"Une question, une suggestion ou une erreur dans un texte ? Écrivez à <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.",
   "Indiquez le modèle de votre téléphone, la version du système et celle de l’application (visible dans Asil, rubrique À propos). Nous répondons dès que possible."]),
  ("L’adhan n’a pas sonné. Que faire ?", ["Ouvrez les Réglages : la vérification de l’adhan montre ce que le téléphone bloque (notifications, alarmes, économie de batterie, Ne pas déranger) et comment le corriger."]),
  ("Les horaires diffèrent de ceux de ma mosquée.", ["Dans les Réglages, choisissez la méthode de calcul et l’école pour Asr utilisées dans votre pays, puis ajustez chaque prière de quelques minutes si besoin."]),
  ("La qibla semble fausse.", ["Éloignez-vous du métal et des aimants, calibrez la boussole en dessinant un 8 avec le téléphone et tenez-le à plat."]),
  ("Comment changer la langue ?", ["Touchez le globe en haut de n’importe quelle page. Vous restez sur la même page."]),
  ("Asil a-t-il besoin d’internet ?", ["Non. Tout fonctionne hors ligne, sauf la recherche en direct des mosquées à proximité, les cartes et le cours de l’or et de l’argent pour la zakat."]),
  ("Comment transférer mes données vers un nouveau téléphone ?", ["Dans Réglages › Sauvegarde, enregistrez un fichier, copiez-le sur le nouveau téléphone et restaurez-le."]),
 ]),
 "ar": ("الدعم", [
  ("تواصل معنا", [
   f"سؤال أو اقتراح أو خطأ في نص؟ راسلنا على <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.",
   "اذكر من فضلك طراز هاتفك وإصدار نظامه ورقم إصدار التطبيق (تجده في أصيل في صفحة «حول»). نردّ في أقرب وقت."]),
  ("لم يُرفع الأذان، ماذا أفعل؟", ["افتح الإعدادات: فحص الأذان هناك يبيّن ما يمنعه الهاتف (الإشعارات، المنبهات، توفير البطارية، عدم الإزعاج) وطريقة إصلاحه."]),
  ("المواقيت تختلف عن مسجدي.", ["اختر في الإعدادات طريقة الحساب ومذهب العصر المعتمدين في بلدك، ثم عدّل أي صلاة ببضع دقائق إن لزم."]),
  ("اتجاه القبلة يبدو خاطئاً.", ["ابتعد عن المعادن والمغناطيس، وعايِر البوصلة برسم رقم 8 بالهاتف، وأمسكه مستوياً."]),
  ("كيف أغيّر اللغة؟", ["اضغط على الكرة الأرضية أعلى أي صفحة، وتبقى في الصفحة نفسها."]),
  ("هل يحتاج أصيل إلى الإنترنت؟", ["لا. كل شيء يعمل دون إنترنت ما عدا البحث المباشر عن المساجد القريبة، والخرائط، وسعر الذهب والفضة في صفحة الزكاة."]),
  ("كيف أنقل بياناتي إلى هاتف جديد؟", ["من الإعدادات › النسخ الاحتياطي احفظ ملفاً، وانسخه إلى الهاتف الجديد واسترجعه هناك."]),
 ]),
}

TERMS = {
 "en": ("Terms of Use", [
  ("", [
   "Asil is free, with no ads and no subscription. It is provided as is, without any warranty.",
   "Prayer times are calculated from astronomical formulas and the method you choose. When in doubt, check them with your local mosque.",
   "The religious content comes from the sources listed in the app. It helps learning and remembrance but does not replace a qualified scholar, and the schools of thought may differ. Translations are not official.",
   "Donations are voluntary and unlock nothing. In the app they are handled by Google Play or the App Store; on this website, by Ko-fi.",
   "Akayamo is not liable for any loss arising from the use of the app, such as an adhan blocked by the phone’s settings.",
   "Using the app means you accept these terms. They may change with new versions of the app; the current version is always on this page.",
   f"Contact: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
 "fr": ("Conditions d’utilisation", [
  ("", [
   "Asil est gratuit, sans publicité ni abonnement. Il est fourni tel quel, sans aucune garantie.",
   "Les horaires sont calculés par des formules astronomiques et la méthode que vous choisissez. En cas de doute, vérifiez auprès de votre mosquée.",
   "Le contenu religieux provient des sources citées dans l’application. Il aide à apprendre et à se rappeler d’Allah mais ne remplace pas un savant qualifié, et les écoles peuvent diverger. Les traductions ne sont pas officielles.",
   "Les dons sont volontaires et ne débloquent rien. Dans l’application, ils sont traités par Google Play ou l’App Store ; sur ce site, par Ko-fi.",
   "Akayamo n’est pas responsable des dommages liés à l’usage de l’application, comme un adhan bloqué par les réglages du téléphone.",
   "Utiliser l’application vaut acceptation de ces conditions, qui peuvent évoluer avec les nouvelles versions ; la version en vigueur est toujours sur cette page.",
   f"Contact : <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
 "ar": ("شروط الاستخدام", [
  ("", [
   "أصيل مجاني، بلا إعلانات ولا اشتراك. يُقدَّم كما هو دون أي ضمان.",
   "تُحسب مواقيت الصلاة بمعادلات فلكية وبالطريقة التي تختارها. عند الشك تحقّق منها مع مسجدك.",
   "المحتوى الديني مأخوذ من المصادر المذكورة في التطبيق. هو عون على التعلّم والذكر ولا يغني عن عالم مؤهل، وقد تختلف المذاهب. والترجمات غير رسمية.",
   "التبرعات اختيارية ولا تفتح أي ميزة. داخل التطبيق تتم عبر Google Play أو App Store، وعلى هذا الموقع عبر Ko-fi.",
   "لا تتحمل Akayamo مسؤولية أي ضرر ناتج عن استعمال التطبيق، كأذان منعته إعدادات الهاتف.",
   "استعمالك للتطبيق قبولٌ لهذه الشروط، وقد تتغير مع الإصدارات الجديدة، والنسخة السارية موجودة دائماً في هذه الصفحة.",
   f"للتواصل: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>"]),
 ]),
}

KOFI = "https://ko-fi.com/akayamo"

# Donation page (Ko-fi). Lives on the website only: the app itself never links to a payment method other than
# Google Play / App Store (Play payments policy, App Store 3.1.1).
DONATE = {
 "en": ("Support Asil", [
  ("", [
   "Asil is free, with no ads and no subscription, and it will stay that way. It is built and maintained by Akayamo, an independent developer.",
   "If the app helps you and you wish to support its development (new features, translations, content review), you can make a voluntary donation through Ko-fi, by card or PayPal.",
   f"<p><a class=\"btn\" href=\"{KOFI}\" target=\"_blank\" rel=\"noopener\">Donate with Ko-fi</a></p>",
   "A donation is voluntary and unlocks nothing: every feature of Asil is free for everyone. Ko-fi handles the payment; Akayamo receives no card or bank details.",
   "May Allah reward you for your support."]),
 ]),
 "fr": ("Soutenir Asil", [
  ("", [
   "Asil est gratuit, sans publicité ni abonnement, et le restera. Il est conçu et maintenu par Akayamo, développeur indépendant.",
   "Si l’application vous aide et que vous souhaitez soutenir son développement (nouvelles fonctions, traductions, relecture des contenus), vous pouvez faire un don volontaire via Ko-fi, par carte ou PayPal.",
   f"<p><a class=\"btn\" href=\"{KOFI}\" target=\"_blank\" rel=\"noopener\">Faire un don avec Ko-fi</a></p>",
   "Un don est volontaire et ne débloque rien : toutes les fonctions d’Asil sont gratuites pour tous. Ko-fi traite le paiement ; Akayamo ne reçoit aucune donnée bancaire.",
   "Qu’Allah vous récompense pour votre soutien."]),
 ]),
 "ar": ("ادعم أصيل", [
  ("", [
   "أصيل مجاني، بلا إعلانات ولا اشتراك، وسيبقى كذلك. يصمّمه ويطوّره Akayamo، وهو مطوّر مستقل.",
   "إن كان التطبيق يفيدك وأحببت دعم تطويره (ميزات جديدة، ترجمات، مراجعة المحتوى)، يمكنك التبرع تطوعاً عبر Ko-fi بالبطاقة أو PayPal.",
   f"<p><a class=\"btn\" href=\"{KOFI}\" target=\"_blank\" rel=\"noopener\">تبرّع عبر Ko-fi</a></p>",
   "التبرع اختياري ولا يفتح أي ميزة: كل ميزات أصيل مجانية للجميع. تتولى Ko-fi عملية الدفع، ولا يصل إلى Akayamo أي بيان بنكي أو بيانات بطاقة.",
   "جزاك الله خيراً على دعمك."]),
 ]),
}

DEV = {'en': ('Always growing', 'Asil is in continuous development: new content and improvements come with each version. We look forward to your feedback and your ideas for other useful Islamic content, so that everything a Muslim needs is gathered in one app.'), 'fr': ('En développement continu', 'Asil est en développement continu : chaque version apporte de nouveaux contenus et des améliorations. Nous attendons vos remarques et vos idées d’autres contenus islamiques utiles, pour réunir dans une seule application tout ce dont un musulman a besoin.'), 'ar': ('في تطوير مستمر', 'أصيل في مرحلة تطوير متواصلة: كل إصدار يأتي بمحتوى جديد وتحسينات. ننتظر ملاحظاتكم واقتراحاتكم لأي إضافات أخرى من المحتوى الإسلامي المفيد، ليجتمع كل ما يحتاجه المسلم في تطبيق واحد.')}
