/* Piper Studio — переводы интерфейса.
   Каждая строка: [русский (ключ), English, Latviešu, Deutsch, Français].
   Чтобы добавить язык: допишите столбец во все строки и код языка в LANGS. */
const LANGS=[['ru','Русский'],['en','English'],['lv','Latviešu'],['de','Deutsch'],['fr','Français']];
const ROWS=[
// --- шапка, вкладки
['Озвучка','Synthesis','Ierunāšana','Vertonung','Synthèse'],
['Голоса','Voices','Balsis','Stimmen','Voix'],
['Запуск…','Starting…','Palaišana…','Start…','Démarrage…'],
['ⓘ О программе','ⓘ About','ⓘ Par programmu','ⓘ Über','ⓘ À propos'],
// --- панель фраз
['⇣ Вставить текст','⇣ Paste text','⇣ Ielīmēt tekstu','⇣ Text einfügen','⇣ Coller du texte'],
['＋ Фраза','＋ Phrase','＋ Frāze','＋ Satz','＋ Phrase'],
['Задать имена файлов по порядку из списка (по одному на строку)','Set file names in order from a list (one per line)','Iestatīt failu nosaukumus secīgi no saraksta (pa vienam rindā)','Dateinamen der Reihe nach aus einer Liste setzen (einer pro Zeile)','Définir les noms de fichiers dans l\'ordre depuis une liste (un par ligne)'],
['🏷 Имена из файла…','🏷 Names from file…','🏷 Nosaukumi no faila…','🏷 Namen aus Datei…','🏷 Noms depuis un fichier…'],
['Ctrl+Enter в фразе — прослушать','Ctrl+Enter in a phrase — listen','Ctrl+Enter frāzē — noklausīties','Strg+Enter im Satz — anhören','Ctrl+Entrée dans une phrase — écouter'],
['Очистить всё','Clear all','Notīrīt visu','Alles löschen','Tout effacer'],
// --- боковая панель
['Голос','Voice','Balss','Stimme','Voix'],
['Диктор','Speaker','Runātājs','Sprecher','Locuteur'],
['Голосов пока нет — скачайте на вкладке «Голоса».','No voices yet — download one on the “Voices” tab.','Balsu vēl nav — lejupielādējiet cilnē “Balsis”.','Noch keine Stimmen — laden Sie eine im Tab „Stimmen“ herunter.','Aucune voix pour l\'instant — téléchargez-en une dans l\'onglet « Voix ».'],
['Параметры','Settings','Parametri','Parameter','Paramètres'],
['сброс','reset','atiestatīt','zurücksetzen','réinitialiser'],
['Скорость','Speed','Ātrums','Tempo','Vitesse'],
['Выразительность','Expressiveness','Izteiksmīgums','Ausdruck','Expressivité'],
['Неровность ритма','Rhythm variation','Ritma nevienmērība','Rhythmusvariation','Variation du rythme'],
['Громкость','Volume','Skaļums','Lautstärke','Volume'],
['Эффекты голоса','Voice effects','Balss efekti','Stimmeffekte','Effets de voix'],
['выключить','turn off','izslēgt','ausschalten','désactiver'],
['Пресет персонажа','Character preset','Tēla sagatave','Figuren-Preset','Préréglage de personnage'],
['— свои настройки —','— custom —','— savi iestatījumi —','— eigene Einstellungen —','— personnalisé —'],
['Без эффектов','No effects','Bez efektiem','Ohne Effekte','Sans effets'],
['Учёный в лаборатории','Scientist in the lab','Zinātnieks laboratorijā','Wissenschaftler im Labor','Scientifique au labo'],
['Великан','Giant','Milzis','Riese','Géant'],
['Мультяшный','Cartoon','Multfilmu tēls','Zeichentrick','Dessin animé'],
['Бурундук','Chipmunk','Burunduks','Streifenhörnchen','Tamia'],
['Робот','Robot','Robots','Roboter','Robot'],
['Призрак','Ghost','Spoks','Geist','Fantôme'],
['Рация','Walkie-talkie','Rācija','Funkgerät','Talkie-walkie'],
['По телефону','On the phone','Pa telefonu','Am Telefon','Au téléphone'],
['Мегафон','Megaphone','Megafons','Megafon','Mégaphone'],
['Старое радио','Old radio','Vecs radio','Altes Radio','Vieille radio'],
['Большой зал','Large hall','Liela zāle','Großer Saal','Grande salle'],
['Пещера','Cave','Ala','Höhle','Grotte'],
['Высота тона','Pitch','Toņa augstums','Tonhöhe','Hauteur'],
['Эффект','Effect','Efekts','Effekt','Effet'],
['Нет','None','Nav','Keiner','Aucun'],
['Телефон','Telephone','Telefons','Telefon','Téléphone'],
['Сила эффекта','Effect strength','Efekta stiprums','Effektstärke','Intensité de l\'effet'],
['Реверберация','Reverb','Reverberācija','Hall','Réverbération'],
['Размер помещения','Room size','Telpas izmērs','Raumgröße','Taille de la pièce'],
['Эхо','Echo','Atbalss','Echo','Écho'],
['Задержка эха','Echo delay','Atbalss aizture','Echo-Verzögerung','Délai de l\'écho'],
['Кнопка ▶ у фразы сразу проигрывает с эффектами.','The ▶ button on a phrase plays it with the effects.','Poga ▶ pie frāzes atskaņo to ar efektiem.','Die ▶-Taste am Satz spielt ihn mit Effekten ab.','Le bouton ▶ d\'une phrase la joue avec les effets.'],
['Файлы','Files','Faili','Dateien','Fichiers'],
['Папка для WAV','WAV folder','WAV mape','WAV-Ordner','Dossier WAV'],
['Открыть','Open','Atvērt','Öffnen','Ouvrir'],
['Нумеровать автоматические имена (01_, 02_…)','Number automatic names (01_, 02_…)','Numurēt automātiskos nosaukumus (01_, 02_…)','Automatische Namen nummerieren (01_, 02_…)','Numéroter les noms automatiques (01_, 02_…)'],
['Имена файлов латиницей','File names in Latin letters only','Failu nosaukumi tikai latīņu burtiem','Dateinamen nur mit lateinischen Buchstaben','Noms de fichiers en lettres latines uniquement'],
['Ещё и общий файл со всеми фразами','Also one combined file with all phrases','Arī kopīgs fails ar visām frāzēm','Zusätzlich eine Gesamtdatei mit allen Sätzen','Aussi un fichier unique avec toutes les phrases'],
['Пауза между фразами','Pause between phrases','Pauze starp frāzēm','Pause zwischen Sätzen','Pause entre les phrases'],
['Готово к работе','Ready','Gatavs darbam','Bereit','Prêt'],
['стоп','stop','apturēt','Stopp','arrêter'],
['▶ Озвучить все ({n})','▶ Synthesize all ({n})','▶ Ierunāt visu ({n})','▶ Alle vertonen ({n})','▶ Tout synthétiser ({n})'],
['Идёт озвучка…','Synthesizing…','Notiek ierunāšana…','Vertonung läuft…','Synthèse en cours…'],
['Останавливаю…','Stopping…','Apturu…','Wird gestoppt…','Arrêt…'],
['Ошибка','Error','Kļūda','Fehler','Erreur'],
['Готово','Done','Gatavs','Fertig','Terminé'],
['Остановлено','Stopped','Apturēts','Gestoppt','Arrêté'],
['{n} файл(ов)','{n} file(s)','{n} fails(-i)','{n} Datei(en)','{n} fichier(s)'],
[', ошибок: ',', errors: ',', kļūdas: ',', Fehler: ',', erreurs : '],
['открыть папку','open folder','atvērt mapi','Ordner öffnen','ouvrir le dossier'],
['Озвучено файлов: {n}','Files synthesized: {n}','Ierunāti faili: {n}','Vertonte Dateien: {n}','Fichiers synthétisés : {n}'],
[' + общий файл',' + combined file',' + kopīgais fails',' + Gesamtdatei',' + fichier combiné'],
// --- единицы
[' мс',' ms',' ms',' ms',' ms'],
[' полут.',' st',' pust.',' HT',' dt'],
['выкл','off','izsl.','aus','désact.'],
['комната','room','istaba','Zimmer','pièce'],
['зал','hall','zāle','Saal','salle'],
['огромный','huge','milzīga','riesig','immense'],
[' МБ',' MB',' MB',' MB',' Mo'],
[' с',' s',' s',' s',' s'],
['{n} симв.','{n} chars','{n} rakstz.','{n} Zeichen','{n} car.'],
// --- карточки фраз
['Текст фразы…','Phrase text…','Frāzes teksts…','Satztext…','Texte de la phrase…'],
['имя файла (авто)','file name (auto)','faila nosaukums (auto)','Dateiname (auto)','nom du fichier (auto)'],
['Прослушать (Ctrl+Enter)','Listen (Ctrl+Enter)','Noklausīties (Ctrl+Enter)','Anhören (Strg+Enter)','Écouter (Ctrl+Entrée)'],
['Выше','Move up','Augstāk','Nach oben','Monter'],
['Ниже','Move down','Zemāk','Nach unten','Descendre'],
['Удалить','Delete','Dzēst','Löschen','Supprimer'],
['озвучка','synthesizing','ierunā','wird vertont','synthèse'],
['Прослушать файл','Play file','Atskaņot failu','Datei abspielen','Écouter le fichier'],
['ошибка','error','kļūda','Fehler','erreur'],
['авто','auto','auto','auto','auto'],
// --- голоса
['Поиск: имя, язык…','Search: name, language…','Meklēt: nosaukums, valoda…','Suche: Name, Sprache…','Rechercher : nom, langue…'],
['Любое качество','Any quality','Jebkura kvalitāte','Beliebige Qualität','Toute qualité'],
['Только установленные','Installed only','Tikai instalētās','Nur installierte','Installées uniquement'],
['⟳ Обновить список','⟳ Refresh list','⟳ Atjaunot sarakstu','⟳ Liste aktualisieren','⟳ Actualiser la liste'],
['Загружаю каталог…','Loading catalog…','Ielādēju katalogu…','Katalog wird geladen…','Chargement du catalogue…'],
['Папка голосов:','Voices folder:','Balsu mape:','Stimmenordner:','Dossier des voix :'],
['Изменить','Change','Mainīt','Ändern','Modifier'],
['↗ Открыть','↗ Open','↗ Atvērt','↗ Öffnen','↗ Ouvrir'],
['Голоса: huggingface.co/rhasspy/piper-voices','Voices: huggingface.co/rhasspy/piper-voices','Balsis: huggingface.co/rhasspy/piper-voices','Stimmen: huggingface.co/rhasspy/piper-voices','Voix : huggingface.co/rhasspy/piper-voices'],
['Все языки','All languages','Visas valodas','Alle Sprachen','Toutes les langues'],
['Ничего не найдено','Nothing found','Nekas nav atrasts','Nichts gefunden','Aucun résultat'],
['дикторов: {n}','speakers: {n}','runātāji: {n}','Sprecher: {n}','locuteurs : {n}'],
['Послушать образец (онлайн)','Listen to a sample (online)','Noklausīties paraugu (tiešsaistē)','Hörprobe anhören (online)','Écouter un échantillon (en ligne)'],
['Отмена','Cancel','Atcelt','Abbrechen','Annuler'],
['Лицензия голоса','Voice license','Balss licence','Stimmlizenz','Licence de la voix'],
['✓ Установлен','✓ Installed','✓ Instalēta','✓ Installiert','✓ Installée'],
['Выбрать','Select','Izvēlēties','Auswählen','Choisir'],
['⇣ Скачать…','⇣ Download…','⇣ Lejupielādēt…','⇣ Herunterladen…','⇣ Télécharger…'],
['Точно?','Sure?','Tiešām?','Sicher?','Sûr ?'],
['{n} голосов · источник: {src}','{n} voices · source: {src}','{n} balsis · avots: {src}','{n} Stimmen · Quelle: {src}','{n} voix · source : {src}'],
[' (нет сети)',' (offline)',' (nav tīkla)',' (offline)',' (hors ligne)'],
['интернет','internet','internets','Internet','Internet'],
['кэш','cache','kešatmiņa','Cache','cache'],
['встроенный список (старый)','built-in list (old)','iebūvētais saraksts (vecs)','integrierte Liste (alt)','liste intégrée (ancienne)'],
// --- окно импорта
['Вставить текст и разбить на фразы','Paste text and split it into phrases','Ielīmēt tekstu un sadalīt frāzēs','Text einfügen und in Sätze aufteilen','Coller le texte et le découper en phrases'],
['Каждая строка','Each line','Katra rinda','Jede Zeile','Chaque ligne'],
['По пустой строке','By blank line','Pēc tukšas rindas','Nach Leerzeile','Par ligne vide'],
['По разделителю','By separator','Pēc atdalītāja','Nach Trennzeichen','Par séparateur'],
['По предложениям','By sentence','Pa teikumiem','Nach Sätzen','Par phrases'],
['Разделитель:','Separator:','Atdalītājs:','Trennzeichen:','Séparateur :'],
['📋 Вставить из буфера','📋 Paste from clipboard','📋 Ielīmēt no starpliktuves','📋 Aus Zwischenablage einfügen','📋 Coller depuis le presse-papiers'],
['📂 Открыть .txt','📂 Open .txt','📂 Atvērt .txt','📂 .txt öffnen','📂 Ouvrir un .txt'],
['Очистить','Clear','Notīrīt','Leeren','Effacer'],
['Правая кнопка мыши — вырезать, копировать, вставить','Right-click — cut, copy, paste','Labā peles poga — izgriezt, kopēt, ielīmēt','Rechtsklick — Ausschneiden, Kopieren, Einfügen','Clic droit — couper, copier, coller'],
['Текст для озвучки','Text to synthesize','Teksts ierunāšanai','Zu vertonender Text','Texte à synthétiser'],
['Вставьте или напишите текст здесь — его можно править прямо тут.\n\nИмя файла можно задать прямо в строке:\nprivet | Привет, я учёный!\nexperiment_start | Начинаем первый опыт.',
 'Paste or type text here — you can edit it right here.\n\nYou can set a file name right in the line:\nhello | Hello, I am a scientist!\nexperiment_start | Let\'s begin the first experiment.',
 'Ielīmējiet vai ierakstiet tekstu šeit — to var labot tepat.\n\nFaila nosaukumu var norādīt tieši rindā:\nsveiki | Sveiki, es esmu zinātnieks!\nexperiment_start | Sākam pirmo eksperimentu.',
 'Text hier einfügen oder eingeben — er lässt sich direkt hier bearbeiten.\n\nDer Dateiname kann direkt in der Zeile stehen:\nhallo | Hallo, ich bin Wissenschaftler!\nexperiment_start | Wir beginnen das erste Experiment.',
 'Collez ou tapez le texte ici — vous pouvez le modifier directement.\n\nLe nom du fichier peut être indiqué dans la ligne :\nbonjour | Bonjour, je suis un scientifique !\nexperiment_start | Commençons la première expérience.'],
['Имена файлов','File names','Failu nosaukumi','Dateinamen','Noms de fichiers'],
['Загрузить список имён из файла','Load a list of names from a file','Ielādēt nosaukumu sarakstu no faila','Namensliste aus Datei laden','Charger une liste de noms depuis un fichier'],
['Необязательно.\nПо одному имени\nна строку, по порядку фраз:\n\nintro\nscientist_hello\ncell_found',
 'Optional.\nOne name\nper line, in phrase order:\n\nintro\nscientist_hello\ncell_found',
 'Nav obligāti.\nPa vienam nosaukumam\nrindā, frāžu secībā:\n\nintro\nscientist_hello\ncell_found',
 'Optional.\nEin Name\npro Zeile, in Satzreihenfolge:\n\nintro\nscientist_hello\ncell_found',
 'Facultatif.\nUn nom\npar ligne, dans l\'ordre des phrases :\n\nintro\nscientist_hello\ncell_found'],
['Что получится','Result','Rezultāts','Ergebnis','Résultat'],
['Имя прямо в строке текста:','Name inside the text line:','Nosaukums tieši teksta rindā:','Name direkt in der Textzeile:','Nom dans la ligne de texte :'],
['имя | текст','name | text','nosaukums | teksts','Name | Text','nom | texte'],
['имя [Tab] текст — из Excel','name [Tab] text — from Excel','nosaukums [Tab] teksts — no Excel','Name [Tab] Text — aus Excel','nom [Tab] texte — depuis Excel'],
['имя ; текст','name ; text','nosaukums ; teksts','Name ; Text','nom ; texte'],
['имя = текст','name = text','nosaukums = teksts','Name = Text','nom = texte'],
['не искать','don\'t look for a name','nemeklēt','nicht suchen','ne pas chercher'],
['Имя из строки главнее имени из списка. Заданные имена используются как есть, без номера.','A name in the line overrides the list. Given names are used as is, without a number.','Nosaukums rindā ir svarīgāks par saraksta nosaukumu. Norādītie nosaukumi tiek izmantoti bez izmaiņām un bez numura.','Ein Name in der Zeile hat Vorrang vor der Liste. Angegebene Namen werden unverändert und ohne Nummer verwendet.','Un nom dans la ligne prime sur la liste. Les noms indiqués sont utilisés tels quels, sans numéro.'],
['Добавить к списку','Add to list','Pievienot sarakstam','Zur Liste hinzufügen','Ajouter à la liste'],
['Заменить список','Replace list','Aizstāt sarakstu','Liste ersetzen','Remplacer la liste'],
['Фраз: {n}','Phrases: {n}','Frāzes: {n}','Sätze: {n}','Phrases : {n}'],
[' · имён в списке: {n}',' · names in list: {n}',' · nosaukumi sarakstā: {n}',' · Namen in der Liste: {n}',' · noms dans la liste : {n}'],
[' (не совпадает)',' (mismatch)',' (nesakrīt)',' (stimmt nicht überein)',' (ne correspond pas)'],
['Здесь будет видно, как текст разобьётся на фразы.','Here you will see how the text is split into phrases.','Šeit redzēsiet, kā teksts tiks sadalīts frāzēs.','Hier sehen Sie, wie der Text in Sätze aufgeteilt wird.','Ici, vous verrez comment le texte sera découpé en phrases.'],
// --- лицензия голоса
['Карточка модели (MODEL_CARD):','Model card (MODEL_CARD):','Modeļa kartīte (MODEL_CARD):','Modellkarte (MODEL_CARD):','Fiche du modèle (MODEL_CARD) :'],
['Загрузка…','Loading…','Ielāde…','Wird geladen…','Chargement…'],
['Открыть страницу голоса на HuggingFace ↗','Open the voice page on HuggingFace ↗','Atvērt balss lapu HuggingFace ↗','Stimmenseite auf HuggingFace öffnen ↗','Ouvrir la page de la voix sur HuggingFace ↗'],
['Я ознакомился с лицензией голоса и принимаю её условия','I have read the voice license and accept its terms','Esmu iepazinies ar balss licenci un piekrītu tās noteikumiem','Ich habe die Stimmlizenz gelesen und akzeptiere ihre Bedingungen','J\'ai lu la licence de la voix et j\'en accepte les conditions'],
['Закрыть','Close','Aizvērt','Schließen','Fermer'],
['⇣ Скачать','⇣ Download','⇣ Lejupielādēt','⇣ Herunterladen','⇣ Télécharger'],
['Лицензия голоса — {k}','Voice license — {k}','Balss licence — {k}','Stimmlizenz — {k}','Licence de la voix — {k}'],
['Загружаю карточку модели…','Loading model card…','Ielādēju modeļa kartīti…','Modellkarte wird geladen…','Chargement de la fiche du modèle…'],
['Указанная лицензия:','License stated:','Norādītā licence:','Angegebene Lizenz:','Licence indiquée :'],
['Карточку загрузить не удалось','Could not load the model card','Kartīti neizdevās ielādēt','Modellkarte konnte nicht geladen werden','Impossible de charger la fiche'],
// --- о программе
['Автор','Author','Autors','Autor','Auteur'],
['Лицензия программы','Program license','Programmas licence','Programmlizenz','Licence du programme'],
['полный текст','full text','pilns teksts','Volltext','texte intégral'],
['Piper 1.2 (rhasspy/piper, старая версия)','Piper 1.2 (rhasspy/piper, old version)','Piper 1.2 (rhasspy/piper, vecā versija)','Piper 1.2 (rhasspy/piper, alte Version)','Piper 1.2 (rhasspy/piper, ancienne version)'],
['eSpeak NG (фонемизация, внутри piper-tts)','eSpeak NG (phonemization, inside piper-tts)','eSpeak NG (fonemizācija, piper-tts sastāvā)','eSpeak NG (Phonemisierung, in piper-tts)','eSpeak NG (phonémisation, dans piper-tts)'],
['Понятно','Got it','Skaidrs','Verstanden','Compris'],
['Версия {v} · оболочка для Piper TTS','Version {v} · a front-end for Piper TTS','Versija {v} · Piper TTS saskarne','Version {v} · Oberfläche für Piper TTS','Version {v} · interface pour Piper TTS'],
['Язык интерфейса','Interface language','Saskarnes valoda','Oberflächensprache','Langue de l\'interface'],
// --- контекстное меню
['Отменить','Undo','Atsaukt','Rückgängig','Annuler'],
['Повторить','Redo','Atkārtot','Wiederholen','Rétablir'],
['Вырезать','Cut','Izgriezt','Ausschneiden','Couper'],
['Копировать','Copy','Kopēt','Kopieren','Copier'],
['Вставить','Paste','Ielīmēt','Einfügen','Coller'],
['Выделить всё','Select all','Atlasīt visu','Alles auswählen','Tout sélectionner'],
['Разделить фразу здесь','Split the phrase here','Sadalīt frāzi šeit','Satz hier teilen','Couper la phrase ici'],
['Объединить со следующей','Merge with the next one','Apvienot ar nākamo','Mit dem nächsten verbinden','Fusionner avec la suivante'],
// --- уведомления
['Не удалось воспроизвести','Could not play','Neizdevās atskaņot','Wiedergabe fehlgeschlagen','Lecture impossible'],
['Образец недоступен (нужен интернет)','Sample unavailable (internet needed)','Paraugs nav pieejams (vajadzīgs internets)','Hörprobe nicht verfügbar (Internet nötig)','Échantillon indisponible (Internet requis)'],
['Файл не найден','File not found','Fails nav atrasts','Datei nicht gefunden','Fichier introuvable'],
['Пустая фраза','Empty phrase','Tukša frāze','Leerer Satz','Phrase vide'],
['Сначала скачайте и выберите голос','Download and select a voice first','Vispirms lejupielādējiet un izvēlieties balsi','Bitte zuerst eine Stimme herunterladen und auswählen','Téléchargez et choisissez d\'abord une voix'],
['Буфер обмена недоступен — используйте Ctrl+V','Clipboard unavailable — use Ctrl+V','Starpliktuve nav pieejama — izmantojiet Ctrl+V','Zwischenablage nicht verfügbar — Strg+V verwenden','Presse-papiers indisponible — utilisez Ctrl+V'],
['Буфер обмена пуст','Clipboard is empty','Starpliktuve ir tukša','Zwischenablage ist leer','Le presse-papiers est vide'],
['Загружен файл: {f}','File loaded: {f}','Ielādēts fails: {f}','Datei geladen: {f}','Fichier chargé : {f}'],
['Имена загружены: {f}','Names loaded: {f}','Nosaukumi ielādēti: {f}','Namen geladen: {f}','Noms chargés : {f}'],
['Сначала добавьте фразы','Add phrases first','Vispirms pievienojiet frāzes','Bitte zuerst Sätze hinzufügen','Ajoutez d\'abord des phrases'],
['Имена заданы: {n} из {m}','Names set: {n} of {m}','Nosaukumi iestatīti: {n} no {m}','Namen gesetzt: {n} von {m}','Noms définis : {n} sur {m}'],
[' (в файле {k} строк — проверьте порядок)',' (the file has {k} lines — check the order)',' (failā ir {k} rindas — pārbaudiet secību)',' (die Datei hat {k} Zeilen — Reihenfolge prüfen)',' (le fichier contient {k} lignes — vérifiez l\'ordre)'],
['Нет фраз','No phrases','Nav frāžu','Keine Sätze','Aucune phrase'],
['Добавлено фраз: {n}','Phrases added: {n}','Pievienotas frāzes: {n}','Sätze hinzugefügt: {n}','Phrases ajoutées : {n}'],
['Нажмите ещё раз, чтобы очистить','Click again to clear','Noklikšķiniet vēlreiz, lai notīrītu','Zum Löschen erneut klicken','Cliquez à nouveau pour effacer'],
['Голос установлен: {k}','Voice installed: {k}','Balss instalēta: {k}','Stimme installiert: {k}','Voix installée : {k}'],
['Не скачалось: {e}','Download failed: {e}','Lejupielāde neizdevās: {e}','Download fehlgeschlagen: {e}','Échec du téléchargement : {e}'],
['Голос выбран: {k}','Voice selected: {k}','Balss izvēlēta: {k}','Stimme ausgewählt: {k}','Voix choisie : {k}'],
['Удалён: {k}','Deleted: {k}','Dzēsts: {k}','Gelöscht: {k}','Supprimée : {k}'],
['Piper не найден','Piper not found','Piper nav atrasts','Piper nicht gefunden','Piper introuvable'],
['Скачайте хотя бы один голос, например {v}','Download at least one voice, e.g. {v}','Lejupielādējiet vismaz vienu balsi, piemēram, {v}','Laden Sie mindestens eine Stimme herunter, z. B. {v}','Téléchargez au moins une voix, par ex. {v}'],
];

/* Длинные блоки с разметкой — по ключу */
const BLOCKS={
empty_list:{
 ru:'<div class="big">🎙</div><h3>Список фраз пуст</h3>Нажмите <b>«Вставить текст»</b>, чтобы вставить сразу много фраз и разбить их — по строкам, пустым строкам, разделителю или предложениям.<br><br>Каждая фраза озвучится в <b>отдельный WAV-файл</b>.',
 en:'<div class="big">🎙</div><h3>The phrase list is empty</h3>Click <b>“Paste text”</b> to paste many phrases at once and split them — by lines, blank lines, a separator or sentences.<br><br>Each phrase is saved as a <b>separate WAV file</b>.',
 lv:'<div class="big">🎙</div><h3>Frāžu saraksts ir tukšs</h3>Nospiediet <b>“Ielīmēt tekstu”</b>, lai ielīmētu uzreiz daudz frāžu un sadalītu tās — pa rindām, tukšām rindām, atdalītājam vai teikumiem.<br><br>Katra frāze tiks saglabāta <b>atsevišķā WAV failā</b>.',
 de:'<div class="big">🎙</div><h3>Die Satzliste ist leer</h3>Klicken Sie auf <b>„Text einfügen“</b>, um viele Sätze auf einmal einzufügen und aufzuteilen — nach Zeilen, Leerzeilen, Trennzeichen oder Sätzen.<br><br>Jeder Satz wird als <b>eigene WAV-Datei</b> gespeichert.',
 fr:'<div class="big">🎙</div><h3>La liste de phrases est vide</h3>Cliquez sur <b>« Coller du texte »</b> pour coller plusieurs phrases à la fois et les découper — par lignes, lignes vides, séparateur ou phrases.<br><br>Chaque phrase est enregistrée dans un <b>fichier WAV distinct</b>.'},
lic_note:{
 ru:'<b>Голоса — отдельные работы со своими лицензиями.</b> Каждая модель обучена на чужом наборе записей (датасете), и условия использования задаёт автор этого датасета: у одних голосов разрешено почти всё (CC0, CC BY, MIT), у других — <b>только некоммерческое использование</b> (например, CC BY-NC) или обязательно указание автора. Лицензия Piper Studio на голоса <b>не распространяется</b> и никаких прав на них не даёт. Особенно внимательно проверьте условия, если озвучка пойдёт в игру, видео или другой публикуемый/платный проект.',
 en:'<b>Voices are separate works with their own licenses.</b> Each model is trained on someone else\'s recordings (a dataset), and the dataset author sets the terms of use: some voices allow almost anything (CC0, CC BY, MIT), others allow <b>non-commercial use only</b> (e.g. CC BY-NC) or require attribution. The Piper Studio license <b>does not cover</b> the voices and grants no rights to them. Check the terms carefully if the audio goes into a game, video or any published or paid project.',
 lv:'<b>Balsis ir atsevišķi darbi ar savām licencēm.</b> Katrs modelis ir apmācīts uz kāda cita ierakstiem (datu kopas), un lietošanas noteikumus nosaka šīs datu kopas autors: dažas balsis atļauj gandrīz visu (CC0, CC BY, MIT), citas — <b>tikai nekomerciālu lietošanu</b> (piem., CC BY-NC) vai prasa norādīt autoru. Piper Studio licence uz balsīm <b>neattiecas</b> un nedod uz tām nekādas tiesības. Īpaši rūpīgi pārbaudiet noteikumus, ja ierunājums tiks izmantots spēlē, video vai citā publiskā vai maksas projektā.',
 de:'<b>Stimmen sind eigenständige Werke mit eigenen Lizenzen.</b> Jedes Modell wurde mit fremden Aufnahmen (einem Datensatz) trainiert, und der Autor dieses Datensatzes legt die Nutzungsbedingungen fest: Manche Stimmen erlauben fast alles (CC0, CC BY, MIT), andere <b>nur die nicht-kommerzielle Nutzung</b> (z. B. CC BY-NC) oder verlangen eine Namensnennung. Die Lizenz von Piper Studio <b>gilt nicht</b> für die Stimmen und gewährt keine Rechte daran. Prüfen Sie die Bedingungen besonders sorgfältig, wenn die Aufnahmen in ein Spiel, Video oder anderes veröffentlichtes oder kostenpflichtiges Projekt einfließen.',
 fr:'<b>Les voix sont des œuvres distinctes avec leurs propres licences.</b> Chaque modèle est entraîné sur les enregistrements d\'autrui (un jeu de données), et l\'auteur de ce jeu de données fixe les conditions d\'utilisation : certaines voix permettent presque tout (CC0, CC BY, MIT), d\'autres <b>uniquement un usage non commercial</b> (par ex. CC BY-NC) ou exigent la mention de l\'auteur. La licence de Piper Studio <b>ne couvre pas</b> les voix et ne donne aucun droit sur elles. Vérifiez attentivement les conditions si l\'audio est destiné à un jeu, une vidéo ou tout projet publié ou payant.'},
lic_none:{
 ru:'<b>Лицензия в карточке явно не указана.</b> Проверьте источник датасета по ссылке в карточке или на странице голоса.',
 en:'<b>The card does not state a license explicitly.</b> Check the dataset source via the link in the card or on the voice page.',
 lv:'<b>Kartītē licence nav skaidri norādīta.</b> Pārbaudiet datu kopas avotu pēc saites kartītē vai balss lapā.',
 de:'<b>Die Karte nennt keine Lizenz ausdrücklich.</b> Prüfen Sie die Quelle des Datensatzes über den Link in der Karte oder auf der Stimmenseite.',
 fr:'<b>La fiche n\'indique pas explicitement de licence.</b> Vérifiez la source du jeu de données via le lien de la fiche ou la page de la voix.'},
lic_fail:{
 ru:'<b>Не удалось получить лицензию.</b> Откройте страницу голоса на HuggingFace и прочитайте файл MODEL_CARD перед использованием.',
 en:'<b>Could not get the license.</b> Open the voice page on HuggingFace and read the MODEL_CARD file before use.',
 lv:'<b>Neizdevās iegūt licenci.</b> Pirms lietošanas atveriet balss lapu HuggingFace un izlasiet MODEL_CARD failu.',
 de:'<b>Lizenz konnte nicht abgerufen werden.</b> Öffnen Sie vor der Nutzung die Stimmenseite auf HuggingFace und lesen Sie die Datei MODEL_CARD.',
 fr:'<b>Impossible d\'obtenir la licence.</b> Ouvrez la page de la voix sur HuggingFace et lisez le fichier MODEL_CARD avant utilisation.'},
about_note:{
 ru:'Piper Studio — <b>свободная программа</b>: её можно бесплатно использовать, копировать, распространять и изменять на условиях GNU GPL версии 3 или (по вашему выбору) любой более поздней. Если вы распространяете изменённую версию, она тоже должна идти под GPL и с исходным кодом. Программа предоставляется <b>«как есть», без каких-либо гарантий</b>.<br>Лицензия выбрана GPL, потому что программа включает движок Piper (пакет piper-tts), который сам распространяется под GPL-3.0.',
 en:'Piper Studio is <b>free software</b>: you may use, copy, distribute and modify it free of charge under the GNU GPL version 3 or (at your option) any later version. If you distribute a modified version, it must also be under the GPL and come with its source code. The program is provided <b>“as is”, without any warranty</b>.<br>The GPL was chosen because the program includes the Piper engine (the piper-tts package), which is itself licensed under GPL-3.0.',
 lv:'Piper Studio ir <b>brīva programmatūra</b>: to drīkst bez maksas lietot, kopēt, izplatīt un mainīt saskaņā ar GNU GPL 3. versiju vai (pēc jūsu izvēles) jebkuru vēlāku versiju. Ja izplatāt mainītu versiju, arī tai jābūt ar GPL licenci un pirmkodu. Programma tiek nodrošināta <b>“kāda ir”, bez jebkādām garantijām</b>.<br>GPL licence izvēlēta, jo programmā ir iekļauts Piper dzinējs (pakotne piper-tts), kas pats tiek izplatīts ar GPL-3.0 licenci.',
 de:'Piper Studio ist <b>freie Software</b>: Sie dürfen sie kostenlos nutzen, kopieren, weitergeben und verändern – gemäß der GNU GPL Version 3 oder (nach Ihrer Wahl) einer späteren Version. Wenn Sie eine veränderte Version weitergeben, muss auch sie unter der GPL und mit Quellcode erscheinen. Das Programm wird <b>„wie besehen“, ohne jede Gewährleistung</b> bereitgestellt.<br>Die GPL wurde gewählt, weil das Programm die Piper-Engine (Paket piper-tts) enthält, die selbst unter GPL-3.0 steht.',
 fr:'Piper Studio est un <b>logiciel libre</b> : vous pouvez l\'utiliser, le copier, le distribuer et le modifier gratuitement selon les termes de la GNU GPL version 3 ou (à votre choix) toute version ultérieure. Si vous distribuez une version modifiée, elle doit aussi être sous GPL et accompagnée de son code source. Le programme est fourni <b>« tel quel », sans aucune garantie</b>.<br>La GPL a été choisie car le programme inclut le moteur Piper (paquet piper-tts), lui-même sous licence GPL-3.0.'},
about_voices:{
 ru:'<b>⚠ Лицензии голосов — отдельная тема.</b> Голосовые модели не входят в программу, а скачиваются отдельно, и у каждой своя лицензия (некоторые — только для некоммерческого использования). Перед скачиванием программа показывает карточку модели с лицензией — ознакомьтесь с ней. Карточка сохраняется рядом с голосом (<code>*.MODEL_CARD.md</code>), её можно открыть кнопкой «§» на вкладке «Голоса».',
 en:'<b>⚠ Voice licenses are a separate matter.</b> Voice models are not part of the program; they are downloaded separately and each has its own license (some are for non-commercial use only). Before downloading, the program shows the model card with the license — please read it. The card is saved next to the voice (<code>*.MODEL_CARD.md</code>) and can be opened with the “§” button on the “Voices” tab.',
 lv:'<b>⚠ Balsu licences ir atsevišķs jautājums.</b> Balss modeļi nav programmas daļa — tie tiek lejupielādēti atsevišķi, un katram ir sava licence (dažiem — tikai nekomerciālai lietošanai). Pirms lejupielādes programma parāda modeļa kartīti ar licenci — iepazīstieties ar to. Kartīte tiek saglabāta blakus balsij (<code>*.MODEL_CARD.md</code>), to var atvērt ar pogu “§” cilnē “Balsis”.',
 de:'<b>⚠ Stimmlizenzen sind ein eigenes Thema.</b> Stimmmodelle gehören nicht zum Programm, sondern werden separat heruntergeladen, und jedes hat seine eigene Lizenz (manche nur für die nicht-kommerzielle Nutzung). Vor dem Download zeigt das Programm die Modellkarte mit der Lizenz – bitte lesen Sie sie. Die Karte wird neben der Stimme gespeichert (<code>*.MODEL_CARD.md</code>) und lässt sich mit der Taste „§“ im Tab „Stimmen“ öffnen.',
 fr:'<b>⚠ Les licences des voix sont une question à part.</b> Les modèles de voix ne font pas partie du programme ; ils sont téléchargés séparément et chacun a sa propre licence (certains uniquement pour un usage non commercial). Avant le téléchargement, le programme affiche la fiche du modèle avec sa licence — lisez-la. La fiche est enregistrée à côté de la voix (<code>*.MODEL_CARD.md</code>) et peut être ouverte avec le bouton « § » de l\'onglet « Voix ».'},
piper_missing:{
 ru:'<b>Piper не загрузился.</b> Установите: <code>pip install piper-tts</code> в тот же Python, которым запускаете программу.',
 en:'<b>Piper failed to load.</b> Install it: <code>pip install piper-tts</code> into the same Python you use to run the program.',
 lv:'<b>Piper neizdevās ielādēt.</b> Instalējiet: <code>pip install piper-tts</code> tajā pašā Python, ar kuru palaižat programmu.',
 de:'<b>Piper konnte nicht geladen werden.</b> Installieren Sie es mit <code>pip install piper-tts</code> in dasselbe Python, mit dem Sie das Programm starten.',
 fr:'<b>Piper n\'a pas pu être chargé.</b> Installez-le : <code>pip install piper-tts</code> dans le même Python que celui qui lance le programme.'},
};

/* Голос-пример и фильтр языка каталога по умолчанию */
const LANG_VOICE={ru:['ru_RU','ru_RU-irina-medium'],en:['en_US','en_US-lessac-medium'],lv:['lv_LV','lv_LV-aivars-medium'],de:['de_DE','de_DE-thorsten-medium'],fr:['fr_FR','fr_FR-siwis-medium']};

const I18N={};
LANGS.forEach(([code],i)=>{I18N[code]={};ROWS.forEach(r=>{if(r[i]!==undefined)I18N[code][r[0]]=r[i]})});
let LANG='ru';
function t(s,vars){
  let r=(BLOCKS[s]&&(BLOCKS[s][LANG]||BLOCKS[s].ru))||(I18N[LANG]&&I18N[LANG][s])||s;
  if(vars)r=r.replace(/\{(\w+)\}/g,(m,k)=>vars[k]!==undefined?vars[k]:m);
  return r;
}
function detectLang(){
  const n=(navigator.language||'en').slice(0,2).toLowerCase();
  return LANGS.some(l=>l[0]===n)?n:'en';
}
/* Перевести статичный HTML (тексты, placeholder, title, блоки data-i18n-html).
   Исходный русский текст запоминается, поэтому язык можно переключать сколько угодно. */
const CYR=/[А-Яа-яЁё]/;
function trDom(root){
  root=root||document.body;
  const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;
  while((n=w.nextNode())){
    const pe=n.parentElement;
    if(!pe||pe.closest('script,style,textarea,[data-i18n-html],[data-noi18n]'))continue;
    if(n.__ru===undefined){
      const s=n.nodeValue.trim();if(!s||!CYR.test(s))continue;
      n.__ru=s;n.__pre=n.nodeValue.match(/^\s*/)[0];n.__post=n.nodeValue.match(/\s*$/)[0];
    }
    n.nodeValue=n.__pre+t(n.__ru)+n.__post;
  }
  root.querySelectorAll('[placeholder],[title]').forEach(el=>{
    if(el.closest('[data-noi18n]'))return;
    ['placeholder','title'].forEach(a=>{
      if(!el.hasAttribute(a))return;const k='__ru_'+a;
      if(el[k]===undefined){const v=el.getAttribute(a);if(!CYR.test(v))return;el[k]=v}
      el.setAttribute(a,t(el[k]));
    });
  });
  root.querySelectorAll('[data-i18n-html]').forEach(el=>el.innerHTML=t(el.dataset.i18nHtml));
  document.documentElement.lang=LANG;
}
