import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tankspridd.1', explanation={'sv': 'Den som är tankspridd har tankarna på annat håll och märker inte vad som händer runt en. Man glömmer saker, går in i ett rum och vet inte varför, eller svarar fel på en fråga. Det kan hända en kort tid när man är trött eller stressad, men det kan också vara typiskt för en person.',
 'ja': '「tankspridd」は、{考|かんが}えがよそにあって、まわりで{起|お}きていることに{気|き}づかない{状態|じょうたい}です。{物|もの}を{忘|わす}れる、{部屋|へや}に{入|はい}って{何|なに}をしに{来|き}たかわからなくなる、{質問|しつもん}にとんちんかんな{答|こた}えをする、などです。{疲|つか}れやストレスで{少|すこ}しの{間|あいだ}そうなることも、その{人|ひと}の{性格|せいかく}のこともあります。'})
fix('s.ouppmärksam.1', defSv='Som inte märker vad som händer och inte lyssnar ordentligt.', defJa='まわりで{起|お}きていることに{気|き}づかず、ちゃんと{聞|き}いていない。')

reading = ('En dag på kontoret', [
 'Karin ska skriva en viktig text på jobbet. Men det är svårt att koncentrera sig i det öppna kontoret. Kollegor pratar, telefoner ringer och mobilen visar nya meddelanden hela tiden.',
 'Varje meddelande kan distrahera henne. Hon blir distraherad och tappar koncentrationen. Hon försöker multitaska, men det går inte bra.',
 'På mötet efter lunch är hon tankspridd. Hon börjar dagdrömma om sommaren och ser frånvarande ut. – Är du med, Karin? frågar chefen. Hon har varit ouppmärksam och vet inte vad de pratar om.',
 'Efter mötet säger hon till sin kollega Johan att chefen var väldigt arg på henne. – Du tar i nu, säger Johan och skrattar. Han frågade bara om du var med. Karin förstår att hon kanske överreagerar lite.',
 'Nästa dag stänger hon av mobilen och sätter sig i ett tyst rum. Nu går det mycket bättre. Hennes koncentration håller i tre timmar, och texten blir klar.'],
 [ch('q1', 'detail', 'Varför är det svårt för Karin att koncentrera sig?', ['Det är mycket ljud och många meddelanden', 'Hon är sjuk', 'Hon är hungrig', 'Datorn är trasig'],
     'Kollegor pratar, telefoner ringer och mobilen visar nya meddelanden hela tiden.', '{同僚|どうりょう}の{話|はな}し{声|ごえ}、{電話|でんわ}の{音|おと}、スマホのメッセージで{気|き}が{散|ち}ります。'),
  tf('q2', 'detail', 'Det går bra när Karin försöker multitaska.', False,
     'Hon försöker multitaska, men det går inte bra.', 'いくつものことを{同時|どうじ}にしようとしますが、うまくいきません。'),
  ch('q3', 'detail', 'Vad gör Karin på mötet?', ['Hon dagdrömmer om sommaren', 'Hon håller ett tal', 'Hon äter', 'Hon skriver sin text'],
     'Hon börjar dagdrömma om sommaren och ser frånvarande ut.', '{夏|なつ}のことを{空想|くうそう}して、うわの{空|そら}に{見|み}えます。'),
  ch('q4', 'usage', 'Vad menar Johan när han säger ”Du tar i nu”?', ['Att Karin överdriver', 'Att Karin ska jobba hårdare', 'Att Karin ska ta i hand', 'Att Karin har rätt'],
     '– Du tar i nu, säger Johan och skrattar.', '「ta i」は、{実際|じっさい}より{大|おお}げさに{言|い}うという{意味|いみ}です。'),
  tf('q5', 'inference', 'Chefen var mycket arg på Karin.', False,
     'Han frågade bara om du var med.', '{上司|じょうし}はただ、{話|はなし}を{聞|き}いているかどうかを{尋|たず}ねただけです。'),
 ])
conv = ('Ni pratar om koncentration och om vad som distraherar.',
 ['Vad distraherar dig mest när du arbetar eller pluggar?', 'Kan du multitaska? Hur går det?',
  'När brukar du dagdrömma?', 'Vad hjälper dig att koncentrera dig?'])
v2(226, 'koncentration-och-distraktioner', 'Uppmärksamhet och fokus', '{注意|ちゅうい}と{集中|しゅうちゅう}',
   'Lär dig berätta vad som gör att du kan eller inte kan koncentrera dig, och säga att någon överdriver.',
   'どんなときに{集中|しゅうちゅう}できるか、できないかを{話|はな}し、{誰|だれ}かが{大|おお}げさに{言|い}っていると{言|い}えるようになります。',
   'B2', reading, conv, tags=['arbete', 'koncentration', 'känslor'])
