// "Send the link to my PC": GreenCube is a Windows app, but many visitors arrive on a phone.
// Instead of losing them at "Not now", let them send greencube.app to themselves (WhatsApp,
// email, notes...) with the phone's own share menu. Nothing is collected: the phone sends it.
// Used by /buy (the phone step of the fit check) and the homepage (a phones-only line under the CTA).
(() => {
  // i18n:begin (generated: python i18n/i18n.py scripts, words in i18n/scripts.json)
  const TT = {"en":{"text":"GreenCube, the AI that runs on your own PC. Open this on your computer:","url":"https://greencube.app","copied":"Link copied. Paste it somewhere you'll see on your PC.","sent":"Done. Open it when you're at your PC.","line":"On your phone?","link":"Send it to your PC","hi":"Hi! I live on your PC, not your phone.","how":"How should I get there?","wa":"WhatsApp","waSub":"Message it to yourself","mail":"Email","mailSub":"So it's waiting in your inbox at your PC","copy":"Copy the link","more":"Other apps","subj":"GreenCube for my PC","date":"It's a date.","remind":"Want a reminder for when you're at your PC?","tonight":"Tonight, 7 pm","tomorrow":"Tomorrow, 7 pm","hour":"In an hour","gcal":"Google Calendar","ical":"Apple Calendar","skip":"No thanks","close":"Close","ev":"Open GreenCube on your PC","evd":"GreenCube runs on your Windows PC. Open this link on your computer:","bye":"Done. See you at your PC."},"es":{"text":"GreenCube, la IA que funciona en tu propio PC. Ábrelo en tu ordenador:","url":"https://greencube.app/es","copied":"Enlace copiado. Pégalo donde lo veas en tu PC.","sent":"Listo. Ábrelo cuando estés en tu PC.","line":"¿Estás en el móvil?","link":"Envíalo a tu PC","hi":"¡Hola! Vivo en tu PC, no en tu móvil.","how":"¿Cómo llego hasta allí?","wa":"WhatsApp","waSub":"Mándatelo a ti mismo","mail":"Email","mailSub":"Para que te espere en tu correo en el PC","copy":"Copiar el enlace","more":"Otras apps","subj":"GreenCube para mi PC","date":"Hecho.","remind":"¿Te lo recuerdo cuando estés en tu PC?","tonight":"Esta tarde, 19:00","tomorrow":"Mañana, 19:00","hour":"Dentro de una hora","gcal":"Google Calendar","ical":"Calendario de Apple","skip":"No, gracias","close":"Cerrar","ev":"Abre GreenCube en tu PC","evd":"GreenCube funciona en tu PC con Windows. Abre este enlace en tu ordenador:","bye":"Listo. Nos vemos en tu PC."},"pt-br":{"text":"GreenCube, a IA que roda no seu próprio PC. Abra isto no seu computador:","url":"https://greencube.app/pt/","copied":"Link copiado. Cole em algum lugar que você veja no seu PC.","sent":"Pronto. Abra quando estiver no seu PC.","line":"Está no celular?","link":"Envie para o seu PC","hi":"Oi! Eu moro no seu PC, não no seu celular.","how":"Como eu chego até lá?","waSub":"Mande para você mesmo","mail":"E-mail","mailSub":"Para estar na sua caixa de entrada quando abrir o PC","copy":"Copiar o link","more":"Outros apps","subj":"GreenCube para o meu PC","date":"Pronto.","remind":"Quer um lembrete para quando estiver no PC?","tonight":"Hoje, 19h","tomorrow":"Amanhã, 19h","hour":"Daqui a uma hora","gcal":"Google Agenda","ical":"Calendário da Apple","skip":"Não, obrigado","close":"Fechar","ev":"Abrir o GreenCube no PC","evd":"O GreenCube funciona no seu PC com Windows. Abra este link no computador:","bye":"Pronto. Até já no seu PC.","wa":"WhatsApp"},"fr":{"text":"GreenCube, l'IA qui tourne sur votre propre PC. Ouvrez ceci sur votre ordinateur :","url":"https://greencube.app/fr/","copied":"Lien copié. Collez-le là où vous le verrez sur votre PC.","sent":"C'est fait. Ouvrez-le quand vous serez sur votre PC.","line":"Sur votre téléphone ?","link":"Envoyez-le sur votre PC","hi":"Bonjour ! J'habite sur votre PC, pas sur votre téléphone.","how":"Comment je fais pour y aller ?","waSub":"Envoyez-le-vous à vous-même","mail":"E-mail","mailSub":"Il vous attendra dans votre boîte mail sur le PC","copy":"Copier le lien","more":"Autres applis","subj":"GreenCube pour mon PC","date":"C'est envoyé.","remind":"Un rappel pour quand vous serez devant votre PC ?","tonight":"Ce soir, 19 h","tomorrow":"Demain, 19 h","hour":"Dans une heure","gcal":"Google Agenda","ical":"Calendrier Apple","skip":"Non merci","close":"Fermer","ev":"Ouvrir GreenCube sur votre PC","evd":"GreenCube fonctionne sur votre PC Windows. Ouvrez ce lien sur votre ordinateur :","bye":"C'est noté. À bientôt sur votre PC.","wa":"WhatsApp"},"de":{"text":"GreenCube, die KI, die auf deinem eigenen PC läuft. Öffne das auf deinem Computer:","url":"https://greencube.app/de/","copied":"Link kopiert. Füg ihn irgendwo ein, wo du ihn am PC siehst.","sent":"Erledigt. Öffne ihn, wenn du am PC bist.","line":"Am Handy?","link":"Schick es an deinen PC","hi":"Hi! Ich wohne auf deinem PC, nicht auf deinem Handy.","how":"Wie komme ich dorthin?","waSub":"Schick es dir selbst","mail":"E-Mail","mailSub":"Dann wartet es am PC in deinem Postfach","copy":"Link kopieren","more":"Andere Apps","subj":"GreenCube für meinen PC","date":"Erledigt.","remind":"Möchtest du eine Erinnerung, wenn du am PC bist?","tonight":"Heute, 19 Uhr","tomorrow":"Morgen, 19 Uhr","hour":"In einer Stunde","gcal":"Google Kalender","ical":"Apple Kalender","skip":"Nein danke","close":"Schließen","ev":"GreenCube auf dem PC öffnen","evd":"GreenCube läuft auf deinem Windows-PC. Öffne diesen Link am Computer:","bye":"Erledigt. Bis gleich am PC.","wa":"WhatsApp"},"it":{"text":"GreenCube, l'IA che funziona sul tuo PC. Aprilo sul tuo computer:","url":"https://greencube.app/it/","copied":"Link copiato. Incollalo dove lo vedrai sul tuo PC.","sent":"Fatto. Aprilo quando sei al PC.","line":"Sei sul telefono?","link":"Invialo al tuo PC","hi":"Ciao! Vivo sul tuo PC, non sul tuo telefono.","how":"Come ci arrivo?","waSub":"Mandalo a te stesso","mail":"Email","mailSub":"Così lo trovi nella posta quando sei al PC","copy":"Copia il link","more":"Altre app","subj":"GreenCube per il mio PC","date":"Fatto.","remind":"Vuoi un promemoria per quando sei al PC?","tonight":"Stasera, ore 19","tomorrow":"Domani, ore 19","hour":"Tra un'ora","gcal":"Google Calendar","ical":"Calendario Apple","skip":"No, grazie","close":"Chiudi","ev":"Apri GreenCube sul tuo PC","evd":"GreenCube funziona sul tuo PC Windows. Apri questo link sul computer:","bye":"Fatto. Ci vediamo sul tuo PC.","wa":"WhatsApp"},"nl":{"text":"GreenCube, de AI die op je eigen pc draait. Open dit op je computer:","url":"https://greencube.app/nl/","copied":"Link gekopieerd. Plak hem ergens waar je hem op je pc ziet.","sent":"Klaar. Open hem als je achter je pc zit.","line":"Op je telefoon?","link":"Stuur het naar je pc","hi":"Hoi! Ik woon op je pc, niet op je telefoon.","how":"Hoe kom ik daar?","waSub":"Stuur het naar jezelf","mail":"E-mail","mailSub":"Dan staat het klaar in je inbox op je pc","copy":"Link kopiëren","more":"Andere apps","subj":"GreenCube voor mijn pc","date":"Geregeld.","remind":"Wil je een herinnering voor als je achter je pc zit?","tonight":"Vanavond, 19.00 uur","tomorrow":"Morgen, 19.00 uur","hour":"Over een uur","gcal":"Google Agenda","ical":"Apple Agenda","skip":"Nee, bedankt","close":"Sluiten","ev":"Open GreenCube op je pc","evd":"GreenCube werkt op je Windows-pc. Open deze link op je computer:","bye":"Geregeld. Tot zo op je pc.","wa":"WhatsApp"},"pl":{"text":"GreenCube, AI, które działa na twoim PC. Otwórz to na komputerze:","url":"https://greencube.app/pl/","copied":"Link skopiowany. Wklej go tam, gdzie zobaczysz go na PC.","sent":"Gotowe. Otwórz, gdy będziesz przy PC.","line":"Jesteś na telefonie?","link":"Wyślij na swój PC","hi":"Cześć! Mieszkam na Twoim PC, nie w telefonie.","how":"Jak mam się tam dostać?","waSub":"Wyślij do siebie","mail":"E-mail","mailSub":"Będzie czekać w skrzynce na PC","copy":"Kopiuj link","more":"Inne aplikacje","subj":"GreenCube na mój PC","date":"Gotowe.","remind":"Przypomnieć Ci, gdy będziesz przy komputerze?","tonight":"Dziś, 19:00","tomorrow":"Jutro, 19:00","hour":"Za godzinę","gcal":"Kalendarz Google","ical":"Kalendarz Apple","skip":"Nie, dziękuję","close":"Zamknij","ev":"Otwórz GreenCube na PC","evd":"GreenCube działa na Twoim PC z Windows. Otwórz ten link na komputerze:","bye":"Gotowe. Do zobaczenia na PC.","wa":"WhatsApp"},"tr":{"text":"GreenCube, kendi bilgisayarında çalışan yapay zekâ. Bunu bilgisayarında aç:","url":"https://greencube.app/tr/","copied":"Bağlantı kopyalandı. Bilgisayarında göreceğin bir yere yapıştır.","sent":"Tamam. Bilgisayarının başına geçince aç.","line":"Telefonda mısın?","link":"Bilgisayarına gönder","hi":"Merhaba! Ben telefonunda değil, bilgisayarında yaşıyorum.","how":"Oraya nasıl gideyim?","waSub":"Kendine gönder","mail":"E-posta","mailSub":"Bilgisayarında gelen kutunda seni beklesin","copy":"Bağlantıyı kopyala","more":"Diğer uygulamalar","subj":"Bilgisayarım için GreenCube","date":"Tamam.","remind":"Bilgisayar başına geçtiğinde hatırlatalım mı?","tonight":"Bugün 19.00","tomorrow":"Yarın 19.00","hour":"Bir saat sonra","gcal":"Google Takvim","ical":"Apple Takvim","skip":"Hayır, teşekkürler","close":"Kapat","ev":"GreenCube'u bilgisayarında aç","evd":"GreenCube, Windows bilgisayarında çalışır. Bu bağlantıyı bilgisayarında aç:","bye":"Tamam. Bilgisayarında görüşürüz.","wa":"WhatsApp"},"ru":{"text":"GreenCube — ИИ, который работает на вашем ПК. Откройте это на компьютере:","url":"https://greencube.app/ru/","copied":"Ссылка скопирована. Вставьте её туда, где увидите на ПК.","sent":"Готово. Откройте, когда будете за ПК.","line":"Вы с телефона?","link":"Отправить на ПК","hi":"Привет! Я живу на ПК, а не в телефоне.","how":"Как мне туда попасть?","waSub":"Отправьте самому себе","mail":"Эл. почта","mailSub":"Письмо будет ждать вас на ПК","copy":"Скопировать ссылку","more":"Другие приложения","subj":"GreenCube для моего ПК","date":"Готово.","remind":"Напомнить, когда вы будете за ПК?","tonight":"Сегодня в 19:00","tomorrow":"Завтра в 19:00","hour":"Через час","gcal":"Google Календарь","ical":"Календарь Apple","skip":"Нет, спасибо","close":"Закрыть","ev":"Открыть GreenCube на ПК","evd":"GreenCube работает на ПК с Windows. Откройте эту ссылку на компьютере:","bye":"Готово. До встречи на ПК.","wa":"Telegram"},"uk":{"text":"GreenCube — ШІ, який працює на вашому ПК. Відкрийте це на комп'ютері:","url":"https://greencube.app/uk/","copied":"Посилання скопійовано. Вставте його туди, де побачите на ПК.","sent":"Готово. Відкрийте, коли будете за ПК.","line":"Ви з телефона?","link":"Надіслати на ПК","hi":"Привіт! Я живу на ПК, а не в телефоні.","how":"Як мені туди дістатися?","waSub":"Надішліть самому собі","mail":"Ел. пошта","mailSub":"Лист чекатиме на вас на ПК","copy":"Скопіювати посилання","more":"Інші застосунки","subj":"GreenCube для мого ПК","date":"Готово.","remind":"Нагадати, коли ви будете за ПК?","tonight":"Сьогодні о 19:00","tomorrow":"Завтра о 19:00","hour":"За годину","gcal":"Google Календар","ical":"Календар Apple","skip":"Ні, дякую","close":"Закрити","ev":"Відкрити GreenCube на ПК","evd":"GreenCube працює на ПК з Windows. Відкрийте це посилання на комп’ютері:","bye":"Готово. До зустрічі на ПК.","wa":"Telegram"},"id":{"text":"GreenCube, AI yang berjalan di PC-mu sendiri. Buka ini di komputermu:","url":"https://greencube.app/id/","copied":"Link disalin. Tempel di tempat yang akan kamu lihat di PC.","sent":"Beres. Buka saat kamu di depan PC.","line":"Lagi pakai ponsel?","link":"Kirim ke PC-mu","hi":"Hai! Saya tinggal di PC-mu, bukan di ponselmu.","how":"Bagaimana saya bisa ke sana?","waSub":"Kirim ke dirimu sendiri","mail":"Email","mailSub":"Supaya menunggu di kotak masuk saat kamu di PC","copy":"Salin tautan","more":"Aplikasi lain","subj":"GreenCube untuk PC saya","date":"Beres.","remind":"Mau diingatkan saat kamu di depan PC?","tonight":"Hari ini, 19.00","tomorrow":"Besok, 19.00","hour":"Satu jam lagi","gcal":"Google Kalender","ical":"Kalender Apple","skip":"Tidak, terima kasih","close":"Tutup","ev":"Buka GreenCube di PC","evd":"GreenCube berjalan di PC Windows-mu. Buka tautan ini di komputer:","bye":"Beres. Sampai jumpa di PC-mu.","wa":"WhatsApp"},"vi":{"text":"GreenCube, AI chạy trên PC của bạn. Mở link này trên máy tính:","url":"https://greencube.app/vi/","copied":"Đã sao chép link. Dán vào chỗ bạn sẽ thấy trên PC.","sent":"Xong. Mở khi bạn ngồi vào PC.","line":"Đang dùng điện thoại?","link":"Gửi sang PC của bạn","hi":"Chào bạn! Mình sống trên PC, không phải trên điện thoại.","how":"Mình đến đó bằng cách nào?","waSub":"Nhắn cho chính bạn","mail":"Email","mailSub":"Để sẵn trong hộp thư khi bạn mở PC","copy":"Sao chép liên kết","more":"Ứng dụng khác","subj":"GreenCube cho PC của tôi","date":"Xong.","remind":"Bạn có muốn được nhắc khi ngồi vào PC không?","tonight":"Hôm nay, 19:00","tomorrow":"Ngày mai, 19:00","hour":"Một giờ nữa","gcal":"Google Lịch","ical":"Lịch Apple","skip":"Không, cảm ơn","close":"Đóng","ev":"Mở GreenCube trên PC","evd":"GreenCube chạy trên PC Windows của bạn. Hãy mở liên kết này trên máy tính:","bye":"Xong. Hẹn gặp bạn trên PC.","wa":"WhatsApp"},"th":{"text":"GreenCube AI ที่ทำงานบนพีซีของคุณเอง เปิดลิงก์นี้บนคอมพิวเตอร์:","url":"https://greencube.app/th/","copied":"คัดลอกลิงก์แล้ว วางไว้ที่ที่คุณจะเห็นบนพีซี","sent":"เรียบร้อย เปิดเมื่อคุณอยู่หน้าพีซี","line":"ใช้โทรศัพท์อยู่?","link":"ส่งไปที่พีซีของคุณ","hi":"สวัสดี! เราอยู่บนพีซีของคุณ ไม่ใช่บนมือถือ","how":"จะให้เราไปที่นั่นยังไงดี?","waSub":"ส่งหาตัวเอง","mail":"อีเมล","mailSub":"จะได้รออยู่ในกล่องจดหมายตอนเปิดพีซี","copy":"คัดลอกลิงก์","more":"แอปอื่น","subj":"GreenCube สำหรับพีซีของฉัน","date":"เรียบร้อย","remind":"ให้เตือนตอนคุณอยู่หน้าพีซีไหม?","tonight":"วันนี้ 19:00 น.","tomorrow":"พรุ่งนี้ 19:00 น.","hour":"อีกหนึ่งชั่วโมง","gcal":"Google ปฏิทิน","ical":"ปฏิทิน Apple","skip":"ไม่เป็นไร","close":"ปิด","ev":"เปิด GreenCube บนพีซี","evd":"GreenCube ทำงานบนพีซี Windows ของคุณ เปิดลิงก์นี้บนคอมพิวเตอร์:","bye":"เรียบร้อย แล้วเจอกันบนพีซี","wa":"LINE"},"ja":{"text":"GreenCube、自分のPCで動くAI。パソコンでこのリンクを開いてください：","url":"https://greencube.app/ja/","copied":"リンクをコピーしました。PCで見られる場所に貼り付けてください。","sent":"送りました。PCの前で開いてください。","line":"スマホで見ていますか？","link":"PCに送る","hi":"こんにちは！私はスマホではなく、あなたのPCで動きます。","how":"どうやって行けばいいですか？","waSub":"自分宛てに送る","mail":"メール","mailSub":"PCの受信トレイで待っています","copy":"リンクをコピー","more":"ほかのアプリ","subj":"自分のPC用のGreenCube","date":"送信できました。","remind":"PCの前にいる時間にリマインダーを設定しますか？","tonight":"今日 19:00","tomorrow":"明日 19:00","hour":"1時間後","gcal":"Google カレンダー","ical":"Apple カレンダー","skip":"いいえ、結構です","close":"閉じる","ev":"PCでGreenCubeを開く","evd":"GreenCubeはWindows PCで動きます。パソコンでこのリンクを開いてください:","bye":"完了です。PCでお会いしましょう。","wa":"LINE"},"ko":{"text":"GreenCube, 내 PC에서 돌아가는 AI. 컴퓨터에서 이 링크를 여세요:","url":"https://greencube.app/ko/","copied":"링크를 복사했어요. PC에서 볼 수 있는 곳에 붙여 넣으세요.","sent":"보냈어요. PC 앞에서 열어 보세요.","line":"휴대폰으로 보고 계세요?","link":"PC로 보내기","hi":"안녕하세요! 저는 휴대폰이 아니라 PC에서 살아요.","how":"어떻게 갈까요?","waSub":"나에게 보내기","mail":"이메일","mailSub":"PC에서 받은편지함을 열면 바로 보여요","copy":"링크 복사","more":"다른 앱","subj":"내 PC용 GreenCube","date":"완료됐어요.","remind":"PC 앞에 있을 때 알려 드릴까요?","tonight":"오늘 오후 7시","tomorrow":"내일 오후 7시","hour":"1시간 후","gcal":"Google 캘린더","ical":"Apple 캘린더","skip":"괜찮아요","close":"닫기","ev":"PC에서 GreenCube 열기","evd":"GreenCube는 Windows PC에서 작동해요. 컴퓨터에서 이 링크를 여세요:","bye":"완료됐어요. PC에서 만나요.","wa":""},"zh-cn":{"text":"GreenCube，在你自己电脑上运行的 AI。在电脑上打开这个链接：","url":"https://greencube.app/zh/","copied":"链接已复制。贴到你在电脑上能看到的地方。","sent":"好了。到电脑前再打开。","line":"在用手机？","link":"发到你的电脑","hi":"你好！我住在你的电脑里，不在手机里。","how":"我该怎么过去？","waSub":"发给自己","mail":"电子邮件","mailSub":"打开电脑时，它就在收件箱里","copy":"复制链接","more":"其他应用","subj":"我电脑上的 GreenCube","date":"好了。","remind":"需要在你用电脑时提醒你吗？","tonight":"今天 19:00","tomorrow":"明天 19:00","hour":"一小时后","gcal":"Google 日历","ical":"Apple 日历","skip":"不用了","close":"关闭","ev":"在电脑上打开 GreenCube","evd":"GreenCube 在你的 Windows 电脑上运行。请在电脑上打开此链接：","bye":"好了。电脑上见。","wa":""},"zh-tw":{"text":"GreenCube，在你自己電腦上執行的 AI。在電腦上開啟這個連結：","url":"https://greencube.app/zh-tw/","copied":"連結已複製。貼到你在電腦上能看到的地方。","sent":"好了。到電腦前再開啟。","line":"在用手機？","link":"發到你的電腦","hi":"你好！我住在你的電腦裡，不在手機裡。","how":"我該怎麼過去？","waSub":"傳給自己","mail":"電子郵件","mailSub":"打開電腦時，它就在收件匣裡","copy":"複製連結","more":"其他應用程式","subj":"我電腦上的 GreenCube","date":"好了。","remind":"要在你用電腦時提醒你嗎？","tonight":"今天 19:00","tomorrow":"明天 19:00","hour":"一小時後","gcal":"Google 日曆","ical":"Apple 行事曆","skip":"不用了","close":"關閉","ev":"在電腦上打開 GreenCube","evd":"GreenCube 在你的 Windows 電腦上執行。請在電腦上打開這個連結：","bye":"好了。電腦上見。","wa":"LINE"},"hi":{"text":"GreenCube, वह AI जो आपके अपने PC पर चलता है. इसे अपने कंप्यूटर पर खोलें:","url":"https://greencube.app/hi/","copied":"लिंक कॉपी हो गया. इसे वहाँ पेस्ट करें जहाँ PC पर दिखे.","sent":"हो गया. PC पर पहुँचकर खोलें.","line":"फ़ोन पर हैं?","link":"अपने PC पर भेजें","hi":"नमस्ते! मैं आपके PC पर रहता हूँ, फ़ोन पर नहीं।","how":"मैं वहाँ कैसे पहुँचूँ?","waSub":"खुद को भेजें","mail":"ईमेल","mailSub":"PC खोलते ही आपके इनबॉक्स में मिलेगा","copy":"लिंक कॉपी करें","more":"दूसरे ऐप","subj":"मेरे PC के लिए GreenCube","date":"हो गया।","remind":"क्या PC पर बैठने के समय याद दिलाएँ?","tonight":"आज शाम 7 बजे","tomorrow":"कल शाम 7 बजे","hour":"एक घंटे में","gcal":"Google Calendar","ical":"Apple Calendar","skip":"नहीं, धन्यवाद","close":"बंद करें","ev":"PC पर GreenCube खोलें","evd":"GreenCube आपके Windows PC पर चलता है। यह लिंक कंप्यूटर पर खोलें:","bye":"हो गया। PC पर मिलते हैं।","wa":"WhatsApp"},"ar":{"text":"GreenCube، الذكاء الاصطناعي الذي يعمل على حاسوبك. افتح هذا على حاسوبك:","url":"https://greencube.app/ar/","copied":"تم نسخ الرابط. الصقه حيث ستراه على حاسوبك.","sent":"تم. افتحه حين تكون أمام حاسوبك.","line":"على الهاتف؟","link":"أرسله إلى حاسوبك","hi":"مرحبًا! أنا أعيش على حاسوبك، لا على هاتفك.","how":"كيف أصل إلى هناك؟","waSub":"أرسله إلى نفسك","mail":"البريد الإلكتروني","mailSub":"ليكون في انتظارك في بريدك على الحاسوب","copy":"انسخ الرابط","more":"تطبيقات أخرى","subj":"GreenCube لحاسوبي","date":"تم.","remind":"هل تريد تذكيرًا عندما تكون أمام حاسوبك؟","tonight":"اليوم، 7 مساءً","tomorrow":"غدًا، 7 مساءً","hour":"بعد ساعة","gcal":"تقويم Google","ical":"تقويم Apple","skip":"لا، شكرًا","close":"إغلاق","ev":"افتح GreenCube على حاسوبك","evd":"يعمل GreenCube على حاسوبك بنظام Windows. افتح هذا الرابط على الحاسوب:","bye":"تم. نراك على حاسوبك.","wa":"WhatsApp"}};
  const L = (document.documentElement.lang || 'en').toLowerCase(); const S = TT[L] || TT[L.slice(0, 2)] || TT.en;
  const T = S;
  // i18n:end

  const isPhone = () => {
    const ua = navigator.userAgentData;
    const h = (((ua && ua.platform) || '') + ' ' + (navigator.platform || '') + ' ' + (navigator.userAgent || '')).toLowerCase();
    const touch = (navigator.maxTouchPoints || 0) > 1;
    return !!((ua && ua.mobile) || /iphone|ipod|android|mobile|ipad/.test(h) || (/mac/.test(h) && touch));
  };
  const isApple = () => /iphone|ipad|ipod|macintosh/i.test(navigator.userAgent || '');
  const mark = (ev) => { if (window.gcMark) window.gcMark(ev); };

  const toast = (msg) => {
    let t = document.getElementById('stp-toast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'stp-toast';
      t.setAttribute('role', 'status');
      document.body.appendChild(t);
    }
    t.textContent = msg;
    t.classList.add('on');
    clearTimeout(t._h);
    t._h = setTimeout(() => t.classList.remove('on'), 3200);
  };

  const copy = async (url) => {
    try { await navigator.clipboard.writeText(T.text + ' ' + url); toast(T.copied); }
    catch (e) { prompt(T.copied, url); }
  };

  // the phone's own share menu (languages without the card's words yet keep this)
  const share = async (url) => {
    if (navigator.share) {
      try {
        await navigator.share({title: 'GreenCube', text: T.text, url});
        toast(T.sent);
        return true;
      } catch (e) {
        if (e && e.name === 'AbortError') return false; // they closed the share menu
      }
    }
    await copy(url);
    return true;
  };

  // ---- the card (Hector 6 Dec, idea from heyclicky.com): "I live on your PC, not your phone. How should I get there?"
  // WhatsApp / email / copy / other apps, then an optional calendar reminder. Nothing is collected: the phone's own apps
  // send the link, and the reminder goes straight into the visitor's calendar.
  const ICON = {
    wa: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11.6a8.2 8.2 0 0 1-12.1 7.2L4 20l1.3-3.8A8.2 8.2 0 1 1 20 11.6z"/><path d="M9 8.5c.3 2.6 2.3 5 5.1 5.9l1.2-1.2 1.8.8-.4 1.6c-3.9.2-8.6-4.5-8.5-8.4l1.6-.4.8 1.8z"/></svg>',
    mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    copy: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h8"/></svg>',
    line: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4c5 0 9 3 9 7s-4 7.200-9 9v-2.600c-5 0-9-2.600-9-6.400s4-7 9-7z"/><path d="M8 11h.01M12 11h.01M16 11h.01"/></svg>',
    tg: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 4 3 11l6 2.500L19 7l-7.500 8 5.500 4z"/></svg>',
    more: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12"/><path d="m7 8 5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>',
    cal: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
  };
  // the messaging app people use in this language (words: "wa"); none for Korean and Simplified Chinese, whose apps have no web link for it
  const CHAT = { WhatsApp: ['wa', (m) => 'https://wa.me/?text=' + encodeURIComponent(m)], LINE: ['line', (m) => 'https://line.me/R/share?text=' + encodeURIComponent(m)],
    Telegram: ['tg', (m, u) => 'https://t.me/share/url?url=' + encodeURIComponent(u) + '&text=' + encodeURIComponent(T.text)] }[T.wa];
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const utc = (d) => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const times = () => {  // two choices, in the visitor's own time
    const now = new Date(), at = (days, h) => { const d = new Date(now); d.setDate(d.getDate() + days); d.setHours(h, 0, 0, 0); return d; };
    const tomorrow = [T.tomorrow, at(1, 19)];
    return now.getHours() < 18 ? [[T.tonight, at(0, 19)], tomorrow] : [[T.hour, new Date(now.getTime() + 3600e3)], tomorrow];
  };

  const openCard = (url) => new Promise((resolve) => {
    let sent = false;
    const back = el('div', 'stp-back'), card = el('div', 'stp-card');
    card.setAttribute('role', 'dialog'); card.setAttribute('aria-modal', 'true'); card.setAttribute('aria-labelledby', 'stp-h');
    const prevFocus = document.activeElement;
    const close = () => {
      back.classList.remove('on');
      setTimeout(() => back.remove(), 250);
      document.removeEventListener('keydown', onKey);
      if (prevFocus && prevFocus.focus) prevFocus.focus();
      resolve(sent);
    };
    const onKey = (e) => { if (e.key === 'Escape') close(); };
    back.addEventListener('click', (e) => { if (e.target === back) close(); });
    document.addEventListener('keydown', onKey);

    const head = (h, p) => `<button type="button" class="stp-x" aria-label="${esc(T.close)}">&times;</button>`
      + `<img class="stp-cube" src="https://greencube.app/icon-512.png" alt="" width="44" height="44"/>`
      + `<h2 id="stp-h">${esc(h)}</h2><p class="stp-p">${esc(p)}</p>`;
    const opt = (k, label, sub) => `<button type="button" class="stp-opt" data-k="${k}"><span class="stp-ic">${ICON[k]}</span>`
      + `<span class="stp-t"><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</span></button>`;

    const step2 = () => {  // the reminder
      sent = true;
      const ts = times();
      let pick = 0;
      card.innerHTML = head(T.date, T.remind)
        + `<div class="stp-when" role="group">${ts.map((t, i) => `<button type="button" class="stp-chip" aria-pressed="${i === 0}" data-i="${i}">${esc(t[0])}</button>`).join('')}</div>`
        + `<div class="stp-cals">`
        + (isApple() ? '' : `<a class="stp-opt stp-cal" data-c="gcal" target="_blank" rel="noopener"><span class="stp-ic">${ICON.cal}</span><span class="stp-t"><b>${esc(T.gcal)}</b></span></a>`)
        + `<a class="stp-opt stp-cal" data-c="ical"><span class="stp-ic">${ICON.cal}</span><span class="stp-t"><b>${esc(T.ical)}</b></span></a>`
        + (isApple() ? `<a class="stp-opt stp-cal" data-c="gcal" target="_blank" rel="noopener"><span class="stp-ic">${ICON.cal}</span><span class="stp-t"><b>${esc(T.gcal)}</b></span></a>` : '')
        + `</div><button type="button" class="stp-skip">${esc(T.skip)}</button>`;
      const links = () => {
        const start = ts[pick][1], end = new Date(start.getTime() + 15 * 60e3);
        const g = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(T.ev)
          + '&dates=' + utc(start) + '/' + utc(end) + '&details=' + encodeURIComponent(T.evd + ' ' + url);
        const lang = (document.documentElement.lang || 'en').toLowerCase();
        const a = 'https://greencube.app/remind?at=' + start.getTime() + '&l=' + encodeURIComponent(lang) + '&u=' + encodeURIComponent(url);
        card.querySelectorAll('[data-c]').forEach((x) => { x.href = x.dataset.c === 'gcal' ? g : a; });
      };
      links();
      card.querySelectorAll('.stp-chip').forEach((b) => b.addEventListener('click', () => {
        pick = +b.dataset.i;
        card.querySelectorAll('.stp-chip').forEach((c) => c.setAttribute('aria-pressed', c === b));
        links();
      }));
      card.querySelectorAll('[data-c]').forEach((x) => x.addEventListener('click', () => { mark('stp-' + x.dataset.c); setTimeout(() => { toast(T.bye); close(); }, 400); }));
      card.querySelector('.stp-skip').addEventListener('click', () => { mark('stp-skip'); toast(T.bye); close(); });
      card.querySelector('.stp-x').addEventListener('click', close);
      card.querySelector('.stp-chip').focus();
    };

    card.innerHTML = head(T.hi, T.how)
      + (CHAT ? opt(CHAT[0], T.wa, T.waSub) : '') + opt('mail', T.mail, T.mailSub) + opt('copy', T.copy)
      + (navigator.share ? opt('more', T.more) : '');
    card.querySelector('.stp-x').addEventListener('click', close);
    card.querySelectorAll('.stp-opt').forEach((b) => b.addEventListener('click', async () => {
      const k = b.dataset.k, msg = T.text + ' ' + url;
      mark('stp-' + k);
      if (CHAT && k === CHAT[0]) { window.open(CHAT[1](msg, url), '_blank', 'noopener'); step2(); }
      else if (k === 'mail') { location.href = 'mailto:?subject=' + encodeURIComponent(T.subj) + '&body=' + encodeURIComponent(msg); step2(); }
      else if (k === 'copy') { await copy(url); step2(); }
      else if (k === 'more') { if (await share(url)) step2(); }
    }));
    back.appendChild(card);
    document.body.appendChild(back);
    requestAnimationFrame(() => back.classList.add('on'));
    card.querySelector('.stp-opt').focus();
  });

  // returns true when the link was handed off (shared, copied, sent)
  const sendToPC = async (link, from) => {
    let url = typeof link === 'string' ? link : T.url;  // it is also used as a click listener
    // keep where the visitor came from (a partner link like ?src=jack must survive the phone-to-PC hop); else tag send-pc
    try { const u = new URL(url); if (!u.searchParams.has('src')) u.searchParams.set('src', (window.GC_SRC && window.GC_SRC.src) || 'send-pc'); u.searchParams.set('via', 'phone'); url = u.href; } catch (e) {}  // via=phone: src can say 'google.com', so this is what tells us the link was sent from a phone
    if (typeof from === 'string') mark('send-pc-' + from);
    mark('send-pc');  // src=send-pc: a visit or a sale that came through the phone shows in the trails and in Stripe
    return T.hi ? openCard(url) : share(url);
  };
  window.gcSendToPC = sendToPC;
  window.gcIsPhone = isPhone;

  const style = document.createElement('style');
  style.textContent = `
    #stp-toast { position: fixed; left: 50%; bottom: 24px; transform: translate(-50%, 20px); opacity: 0; pointer-events: none;
      max-width: calc(100vw - 32px); padding: 12px 18px; border-radius: 14px; background: #1F2418; color: #fff;
      font-size: 14.5px; line-height: 1.4; text-align: center; z-index: 10001; transition: opacity .25s, transform .25s; }
    #stp-toast.on { opacity: 1; transform: translate(-50%, 0); }
    .send-pc { margin: 14px 0 0; text-align: center; font-size: 15px; color: var(--ink-soft, #545454); }
    .send-pc button { background: none; border: none; padding: 4px 2px; font: inherit; color: var(--forest, #1A1A1A);
      font-weight: 600; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
    .stp-back { position: fixed; inset: 0; z-index: 10000; background: rgba(20, 24, 16, .45); display: flex; align-items: flex-end;
      justify-content: center; opacity: 0; transition: opacity .25s; }
    .stp-back.on { opacity: 1; }
    .stp-card { position: relative; box-sizing: border-box; width: 100%; max-width: 460px; max-height: 92vh; overflow: auto; background: #FBF8F1; color: #1A1A1A;
      border-radius: 24px 24px 0 0; padding: 26px 20px calc(22px + env(safe-area-inset-bottom)); text-align: center;
      box-shadow: 0 -18px 50px -20px rgba(0, 0, 0, .35); transform: translateY(30px); transition: transform .3s cubic-bezier(0.16,1,0.3,1);
      font-family: inherit; }
    .stp-back.on .stp-card { transform: none; }
    @media (min-width: 600px) { .stp-back { align-items: center; } .stp-card { border-radius: 24px; } }
    .stp-cube { display: block; margin: 0 auto 10px; border-radius: 12px; }
    .stp-card h2 { font-size: 21px; line-height: 1.25; margin: 0 0 4px; font-weight: 700; letter-spacing: -.01em; }
    .stp-p { margin: 0 0 16px; color: #545454; font-size: 15.5px; }
    .stp-x { position: absolute; top: 10px; inset-inline-end: 12px; width: 40px; height: 40px; border: 0; background: none; font-size: 26px;
      line-height: 1; color: #545454; cursor: pointer; border-radius: 50%; }
    .stp-opt { display: flex; align-items: center; gap: 12px; width: 100%; min-height: 58px; margin: 0 0 9px; padding: 10px 14px;
      border: 1.5px solid rgba(31, 36, 24, .14); border-radius: 15px; background: #fff; color: #1A1A1A; text-align: start;
      font: inherit; cursor: pointer; text-decoration: none; box-sizing: border-box; }
    .stp-opt:hover, .stp-opt:focus-visible { border-color: #1F2418; }
    .stp-ic { flex: none; width: 38px; height: 38px; border-radius: 11px; background: #E4EDD5; display: grid; place-items: center; }
    .stp-ic svg { width: 21px; height: 21px; fill: none; stroke: #1F2418; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
    .stp-t b { display: block; font-size: 16px; font-weight: 600; }
    .stp-t small { display: block; font-size: 13.5px; color: #6b6b6b; margin-top: 1px; }
    .stp-when { display: flex; gap: 8px; justify-content: center; margin: 0 0 12px; flex-wrap: wrap; }
    .stp-chip { padding: 9px 14px; border-radius: 999px; border: 1.5px solid rgba(31, 36, 24, .2); background: #fff; font: inherit;
      font-size: 14.5px; cursor: pointer; color: #1A1A1A; }
    .stp-chip[aria-pressed="true"] { background: #1F2418; color: #fff; border-color: #1F2418; }
    .stp-skip { margin-top: 4px; background: none; border: 0; padding: 10px; font: inherit; font-size: 14.5px; color: #545454;
      text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
  `;
  document.head.appendChild(style);

  // blog (and any page): <p class="send-pc" data-send-pc="URL"> becomes the line on phones, stays empty elsewhere
  if (isPhone()) document.querySelectorAll('[data-send-pc]').forEach((p) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = T.link + (document.documentElement.dir === 'rtl' ? ' ←' : ' →');
    b.addEventListener('click', () => sendToPC(p.getAttribute('data-send-pc') || T.url, p.getAttribute('data-from') || 'post'));
    p.append(T.line + ' ', b);
  });

  // homepage: a phones-only line right under the main buttons
  const row = document.querySelector('.hero .cta-row');
  if (row && isPhone()) {
    const p = document.createElement('p');
    p.className = 'send-pc';
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = T.link + (document.documentElement.dir === 'rtl' ? ' ←' : ' →');
    b.addEventListener('click', () => sendToPC(T.url, 'home'));
    p.append(T.line + ' ', b);
    row.insertAdjacentElement('afterend', p);
  }
})();
