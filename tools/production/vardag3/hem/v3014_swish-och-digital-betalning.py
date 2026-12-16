import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Swisha mig!', [
 'Erik och tre kompisar ska köpa en present till en vän som fyller år. Erik köper presenten på nätet. Han lägger ut för alla fyra.',
 '– Ni kan betala tillbaka med Swish, skriver han. Mitt mobilnummer är 070-174 06 12. Hos hans bank är det avgiftsfritt att swisha till vänner.',
 'En kompis vill skicka pengar direkt. Han öppnar appen och skriver beloppet. Sedan måste han legitimera sig med BankID och godkänna betalningen. Överföringen går direkt.',
 'Aiko köper en lampa på en loppis. Där finns en QR-kod på bordet. Hon scannar den och swishar 50 kronor. Hon har nästan aldrig kontanter med sig, och det är långt till närmaste uttagsautomat.',
 'I mataffären betalar hon med mobilen. Hon har sitt bankkort i en digital plånbok. Mobilbetalning är vanligt i Sverige.',
 'Aikos mamma i Japan har också en betalapp. – Men med den kan jag inte swisha till dig, skrattar hon.'],
 [ch('q1', 'detail', 'Vem lägger ut för presenten?', ['Erik', 'Aiko', 'En kompis', 'Aikos mamma'],
     'Han lägger ut för alla fyra.', 'エリックがプレゼントを{買|か}って、4{人分|にんぶん}を{立|た}て{替|か}えます。'),
  ch('q2', 'usage', 'Vad betyder det att Erik ”lägger ut för alla fyra”?', ['Han betalar nu och får pengarna av de andra senare.', 'Han lägger presenten på bordet.', 'Han sätter en bild på nätet.', 'Han betalar inte alls.'],
     '– Ni kan betala tillbaka med Swish, skriver han.', '「lägga ut」は、あとで{返|かえ}してもらうつもりで{他|ほか}の{人|ひと}の{分|ぶん}を{払|はら}うことです。だから{友達|ともだち}はスウィッシュでお{金|かね}を{返|かえ}します。'),
  ch('q3', 'detail', 'Vad måste kompisen göra efter att han har skrivit beloppet?', ['Legitimera sig med BankID', 'Ringa banken', 'Scanna en QR-kod', 'Gå till en uttagsautomat'],
     'Sedan måste han legitimera sig med BankID och godkänna betalningen.', '{金額|きんがく}を{入力|にゅうりょく}したあと、バンクIDで{本人確認|ほんにんかくにん}をして{支払|しはら}いを{承認|しょうにん}します。'),
  tf('q4', 'detail', 'Aiko betalar lampan med kontanter.', False,
     'Hon scannar den och swishar 50 kronor.', 'アイコはQRコードを{読|よ}み{取|と}って、スウィッシュで{払|はら}います。'),
  tf('q5', 'inference', 'Aikos mamma kan swisha från Japan till Aiko.', False,
     '– Men med den kan jag inte swisha till dig, skrattar hon.', '{日本|にほん}の{決済|けっさい}アプリでは、スウィッシュでアイコに{送金|そうきん}できません。')])
conv = ('Ni pratar om digital betalning: Swish, betalappar och mobilbetalning i Sverige och Japan.',
 ['Har du Swish? Vad swishar du för?', 'Vilken betalapp använder du i Japan?', 'Har du bankkortet i en digital plånbok?', 'Brukar du lägga ut för vänner? Hur betalar de tillbaka?'])
v3(14, 'swish-och-digital-betalning', 'Swish och digital betalning', 'スウィッシュとデジタル{決済|けっさい}',
   'Lär dig betala och skicka pengar med mobilen i Sverige, till exempel med Swish och en digital plånbok, och hur du visar vem du är när du betalar.',
   'スウィッシュやデジタルウォレットなど、スウェーデンでスマホを{使|つか}って{支払|しはら}いや{送金|そうきん}をする{方法|ほうほう}と、{支払|しはら}いのときに{本人確認|ほんにんかくにん}をする{方法|ほうほう}を{学|まな}びます。',
   'A2', reading, conv, tags=['handel', 'pengar', 'digitalt'],
   factSources=[{'text': 'Swish kostar inget för privatpersoner hos till exempel Swedbank (årsavgift 0 kronor), och pengarna kommer fram direkt.', 'source': 'Swedbank, ”Swish” (prisinformation)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Mobilbetalning är vanligt: 91 procent hade använt Swish under de senaste 30 dagarna.', 'source': 'Riksbanken, Betalningsrapport 2026', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Mobilnumret i texten är ett påhittat nummer ur den serie som PTS har reserverat för fiktion (070-174 06 05–070-174 06 99).', 'source': 'Post- och telestyrelsen (PTS), nummerplan för mobiltelefoni', 'checked': '2026-12-02', 'recheck': 'aldrig'}])
