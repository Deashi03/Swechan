import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Majas första teater', [
 'I kväll ska Maja spela teater i skolan för första gången. Hon står bakom scenen och väntar. Hon är så nervös att hon fingrar på knapparna på sin klänning hela tiden. Hennes kompis Ida pillar på sitt hår.',
 'I publiken sitter Majas mamma Karin och lillebror Nils. Nils är surmulen. Han ville hellre stanna hemma och spela spel. Han sneglar på mammas mobil, men Karin säger nej.',
 'När Maja kommer ut på scenen ser hon att alla stirrar på henne. Hon biter sig i läppen. Sedan tappar hon sin lilla väska på golvet. Maja plockar upp den och fumlar lite med den, men hon börjar ändå säga sina repliker.',
 'Efter några minuter blir hon lugnare. Hon pratar högt och tydligt, och folk skrattar på rätt ställen. Bara en gång blir det tyst: en mobil ringer i publiken. Många blänger på mannen som äger den.',
 'När pjäsen är slut applåderar alla länge. Även Nils klappar händerna och ler. – Du var jättebra, säger han till Maja efteråt. Kan jag också vara med nästa år?',
 ], [
  ch('q1', 'detail', 'Vad gör Maja bakom scenen?', ['Hon fingrar på knapparna på klänningen.', 'Hon äter godis.', 'Hon pratar med Nils.', 'Hon sover.'],
     'Hon är så nervös att hon fingrar på knapparna på sin klänning hela tiden.', '{緊張|きんちょう}して、ドレスのボタンをずっと{指|ゆび}でいじっています。'),
  tf('q2', 'detail', 'Nils är glad att han får gå på teatern.', False,
     'Nils är surmulen.', 'ニルスはむっつりしています。{家|いえ}にいたかったのです。'),
  ch('q3', 'usage', 'Vad betyder det att publiken blänger på mannen?', ['De tittar surt på honom.', 'De ler mot honom.', 'De applåderar honom.', 'De tittar inte på honom.'],
     'Många blänger på mannen som äger den.', '「blänga」は、{怒|おこ}った{目|め}でにらむことです。'),
  ch('q4', 'detail', 'Vad händer när Maja kommer ut på scenen?', ['Hon tappar sin väska.', 'Hon glömmer allt.', 'Hon springer av scenen.', 'Hon börjar gråta.'],
     'Sedan tappar hon sin lilla väska på golvet.', '{小|ちい}さなかばんを{床|ゆか}に{落|お}としてしまいます。'),
  tf('q5', 'inference', 'Nils tycker om pjäsen till slut.', True,
     '– Du var jättebra, säger han till Maja efteråt.', 'ニルスも{拍手|はくしゅ}して、{来年|らいねん}は{自分|じぶん}も{出|で}たいと{言|い}っています。'),
 ])
conv = ('Ni pratar om kroppsspråk och om vad blickar och händer kan visa.',
 ['Vad gör du med händerna när du är nervös?', 'Vad tycker du om att folk stirrar?', 'Hur visar man att man är sur utan att säga något?', 'Applåderar man på samma sätt i Japan och i Sverige?'])
v3(241, 'blickar-miner-och-hander', 'Blickar, miner och händer', '{視線|しせん}、{表情|ひょうじょう}、{手|て}の{動|うご}き',
   'Lär dig beskriva hur människor tittar, vilka miner de gör och vad de gör med händerna, och förstå vad kroppsspråket visar om hur någon mår.',
   '{人|ひと}の{見|み}{方|かた}や{表情|ひょうじょう}、{手|て}の{動|うご}きを{表現|ひょうげん}し、{体|からだ}の{言葉|ことば}がその{人|ひと}の{気持|きも}ちについて{何|なに}を{示|しめ}しているかを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['kroppsspråk', 'känslor', 'människan'])
