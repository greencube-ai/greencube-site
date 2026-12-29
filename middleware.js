// The only address answered here is /remind, the calendar file for the phone's "remind me" button.
export const config = { matcher: ['/remind'] };

export default function middleware(request) {
  return remind(new URL(request.url));
}

// /remind?at=<ms>&l=<lang>&u=<link>: a calendar file for the phone's "remind me" button (send-to-pc.js). Built from the
// address alone, nothing stored. Only greencube.app links go in, so nobody can use it to hand out other links.
const REMIND = {  // same words as ev / evd in i18n/scripts.json
  'en': ['Open GreenCube on your PC', 'GreenCube runs on your PC. Open this link on your computer:'],
  'es': ['Abre GreenCube en tu PC', 'GreenCube funciona en tu PC. Abre este enlace en tu ordenador:'],
  'pt-br': ['Abrir o GreenCube no PC', 'O GreenCube funciona no seu PC. Abra este link no computador:'],
  'fr': ['Ouvrir GreenCube sur votre PC', 'GreenCube fonctionne sur votre PC. Ouvrez ce lien sur votre ordinateur :'],
  'de': ['GreenCube auf dem PC öffnen', 'GreenCube läuft auf deinem PC. Öffne diesen Link am Computer:'],
  'it': ['Apri GreenCube sul tuo PC', 'GreenCube funziona sul tuo PC. Apri questo link sul computer:'],
  'nl': ['Open GreenCube op je pc', 'GreenCube werkt op je pc. Open deze link op je computer:'],
  'pl': ['Otwórz GreenCube na PC', 'GreenCube działa na Twoim PC. Otwórz ten link na komputerze:'],
  'tr': ['GreenCube\'u bilgisayarında aç', 'GreenCube bilgisayarında çalışır. Bu bağlantıyı bilgisayarında aç:'],
  'ru': ['Открыть GreenCube на ПК', 'GreenCube работает на вашем ПК. Откройте эту ссылку на компьютере:'],
  'uk': ['Відкрити GreenCube на ПК', 'GreenCube працює на вашому ПК. Відкрийте це посилання на комп’ютері:'],
  'id': ['Buka GreenCube di PC', 'GreenCube berjalan di PC-mu. Buka tautan ini di komputer:'],
  'vi': ['Mở GreenCube trên PC', 'GreenCube chạy trên PC của bạn. Hãy mở liên kết này trên máy tính:'],
  'th': ['เปิด GreenCube บนพีซี', 'GreenCube ทำงานบนพีซีของคุณ เปิดลิงก์นี้บนคอมพิวเตอร์:'],
  'ja': ['PCでGreenCubeを開く', 'GreenCubeはあなたのPCで動きます。パソコンでこのリンクを開いてください:'],
  'ko': ['PC에서 GreenCube 열기', 'GreenCube는 내 PC에서 작동해요. 컴퓨터에서 이 링크를 여세요:'],
  'zh-cn': ['在电脑上打开 GreenCube', 'GreenCube 在你的电脑上运行。请在电脑上打开此链接：'],
  'zh-tw': ['在電腦上打開 GreenCube', 'GreenCube 在你的電腦上執行。請在電腦上打開這個連結：'],
  'hi': ['PC पर GreenCube खोलें', 'GreenCube आपके PC पर चलता है। यह लिंक कंप्यूटर पर खोलें:'],
  'ar': ['افتح GreenCube على حاسوبك', 'يعمل GreenCube على حاسوبك. افتح هذا الرابط على الحاسوب:'],
};
function remind(url) {
  const now = Date.now();
  let at = Number(url.searchParams.get('at'));
  if (!(at > now - 3600e3 && at < now + 31 * 86400e3)) at = now + 3600e3;
  let link = url.searchParams.get('u') || 'https://greencube.app';
  if (!/^https:\/\/(blog\.)?greencube\.app(\/[\w\-./#?=&%]*)?$/.test(link)) link = 'https://greencube.app';
  const [title, text] = REMIND[url.searchParams.get('l')] || REMIND[(url.searchParams.get('l') || '').slice(0, 2)] || REMIND.en;
  const t = (ms) => new Date(ms).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const e = (s) => s.replace(/\\/g, '\\\\').replace(/[,;]/g, (c) => '\\' + c);
  const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//GreenCube//Reminder//EN', 'METHOD:PUBLISH', 'BEGIN:VEVENT',
    `UID:${at}-${Math.random().toString(36).slice(2)}@greencube.app`, `DTSTAMP:${t(now)}`, `DTSTART:${t(at)}`, `DTEND:${t(at + 15 * 60e3)}`,
    `SUMMARY:${e(title)}`, `DESCRIPTION:${e(text + ' ' + link)}`, `URL:${link}`,
    'BEGIN:VALARM', 'ACTION:DISPLAY', `DESCRIPTION:${e(title)}`, 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n') + '\r\n';
  return new Response(ics, { headers: { 'content-type': 'text/calendar; charset=utf-8',
    'content-disposition': 'inline; filename="greencube-reminder.ics"', 'cache-control': 'no-store' } });
}
