import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.varsamt.1', explanation={'sv': 'Varsamt betyder försiktigt och noga, så att inget går sönder. På paket står ofta ”Hanteras varsamt”, och man kan också hålla ett litet barn varsamt.',
    'ja': '「varsamt」は、{何|なに}も{壊|こわ}れないように、{気|き}をつけて{丁寧|ていねい}にという{意味|いみ}です。{荷物|にもつ}にはよく「{取扱注意|とりあつかいちゅうい}」と{書|か}いてあります。{小|ちい}さな{子|こ}どもをそっと{抱|だ}くときにも{使|つか}えます。'})
reading = ('Ett paket till Japan', [
 'Aiko ska skicka saker till sin mamma i Japan. Priset beror på paketstorleken och vikten. På PostNords sida står maxmåttet för varje storlek och hur mycket paketet högst får väga.',
 'Hon har en kudde och tre koppar. Kudden är lätt men skrymmande. Ett mellanstort paket räcker. Längd plus omkrets får inte vara för mycket.',
 'Hon packar in kopparna i bubbelplast. Sedan måste hon fylla ut med tidningspapper, så att det inte finns något tomrum i kartongen.',
 'Hon tejpar igen kartongen med packtejp. På paketet skriver hon: ”Hanteras varsamt”.',
 'Dokumenten till banken skickar hon som storbrev. En liten bok till en kompis i Sverige skickar Mia som varubrev.',
 'Paketet väger fyra kilo. ”Det kostar mer än sakerna”, skrattar Aiko.'],
 [ch('q1', 'detail', 'Vad beror priset på?', ['Paketstorleken och vikten', 'Färgen på kartongen', 'Vilken dag man skickar', 'Avsändaren'],
     'Priset beror på paketstorleken och vikten.', '{料金|りょうきん}は{荷物|にもつ}のサイズと{重|おも}さによって{変|か}わります。'),
  ch('q2', 'usage', 'Vad betyder det att kudden är skrymmande?', ['Den tar mycket plats men är lätt.', 'Den är tung och liten.', 'Den går lätt sönder.', 'Den är mycket dyr.'],
     'Kudden är lätt men skrymmande.', '「skrymmande」は、{重|おも}くないのに{場所|ばしょ}をとる、つまりかさばるという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vad packar Aiko in kopparna i?', ['Bubbelplast', 'Tidningspapper', 'En kudde', 'Packtejp'],
     'Hon packar in kopparna i bubbelplast.', 'アイコはカップをプチプチ（{気泡緩衝材|きほうかんしょうざい}）で{包|つつ}みます。'),
  tf('q4', 'detail', 'Mia skickar boken som storbrev.', False,
     'En liten bok till en kompis i Sverige skickar Mia som varubrev.', 'ミアは{本|ほん}を{定形外|ていけいがい}{郵便|ゆうびん}ではなく、{小型|こがた}{物品|ぶっぴん}{郵便|ゆうびん}で{送|おく}ります。'),
  tf('q5', 'inference', 'Det är dyrt att skicka paketet.', True,
     '”Det kostar mer än sakerna”, skrattar Aiko.', 'アイコは、{送料|そうりょう}のほうが{中身|なかみ}より{高|たか}いと{笑|わら}っています。')])
conv = ('Ni pratar om paketstorlekar och att packa: hur man packar ömtåliga saker och vad det kostar att skicka paket.',
 ['Hur packar du något som kan gå sönder?', 'Har du skickat ett paket till Japan? Vad kostade det?', 'Sparar du kartonger och bubbelplast?', 'Vilka paketstorlekar finns hos posten i Japan?'])
v4(145, 'paketstorlekar', 'Paketstorlekar', '{荷物|にもつ}のサイズ',
   'Lär dig vad som bestämmer priset på ett paket och hur du packar så att sakerna inte går sönder på vägen.',
   '{荷物|にもつ}の{料金|りょうきん}が{何|なに}で{決|き}まるか、そして{中身|なかみ}が{途中|とちゅう}で{壊|こわ}れないような{梱包|こんぽう}の{仕方|しかた}を{学|まな}びます。',
   'B1', reading, conv, tags=['post'], factSources=[{'text': 'Hos PostNord får ett paket som skickas till ett ombud väga högst 20 kilo, vara högst 1,5 meter långt, och längd plus omkrets får vara högst 3 meter.', 'source': 'PostNord, PostNord Service Point (postnord.se)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Varubrev skickas bara till adresser i Sverige och får väga högst 2 kilo.', 'source': 'PostNord, Varubrev (postnord.se)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
