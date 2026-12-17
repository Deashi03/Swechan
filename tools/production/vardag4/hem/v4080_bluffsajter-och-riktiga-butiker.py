import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Billiga vinterjackor', [
 'Maria letar efter en vinterjacka till sin dotter. På nätet hittar hon en butik som säljer jackor från kända märken för en fjärdedel av det vanliga priset. Hon blir glad först, men sedan tänker hon: det är nog för bra för att vara sant.',
 'Hon tittar närmare på sidan. Det finns ingen adress och inget telefonnummer, och svenskan är konstig. Man kan bara betala med förskottsbetalning till ett konto. – Det här ser ut som en bluffsajt, säger hennes man Anders. En seriös butik har alltid en adress och flera sätt att betala.',
 'Maria läser om butiken på nätet. Många skriver att de har betalat men aldrig fått något. Det var alltså en bluff. – Vilken tur att jag inte köpte något från den oseriösa sidan, säger hon.',
 'På lördagen åker de till en vanlig affär i stan i stället. De går till barnavdelningen. Där står flera klädställningar med jackor i alla färger. Dottern provar tre jackor och hänger tillbaka två av dem.',
 'I kassan tar en försäljare bort larmbrickan från jackan. Den kostar mer än på bluffsajten, men nu vet de att de verkligen får en jacka.'],
 [ch('q1', 'detail', 'Vad tycker Maria först om priset på nätet?', ['Att det är för bra för att vara sant', 'Att det är för högt', 'Att det är vanligt', 'Att det är rätt'],
     'Hon blir glad först, men sedan tänker hon: det är nog för bra för att vara sant.', 'あまりにも{安|やす}いので、「うますぎる{話|はなし}」だと{思|おも}います。'),
  ch('q2', 'detail', 'Hur kan man betala på sidan?', ['Bara i förskott till ett konto', 'Med kort i kassan', 'Efter att man har fått jackan', 'Med mobilen i butiken'],
     'Man kan bara betala med förskottsbetalning till ett konto.', '{口座|こうざ}への{前払|まえばら}いしかできません。'),
  ch('q3', 'usage', 'Vad betyder det att en butik är seriös?', ['Man kan lita på den.', 'Den är billig.', 'Den är rolig.', 'Den finns bara på nätet.'],
     'En seriös butik har alltid en adress och flera sätt att betala.', '「seriös」は{信頼|しんらい}できる、まともなという{意味|いみ}です。'),
  tf('q4', 'inference', 'Andra personer har blivit lurade av samma sida.', True,
     'Många skriver att de har betalat men aldrig fått något.', 'お{金|かね}を{払|はら}ったのに{何|なに}も{届|とど}かなかったと{書|か}いている{人|ひと}がたくさんいるので、だまされた{人|ひと}がいます。'),
  tf('q5', 'detail', 'Dottern köper alla tre jackorna.', False,
     'Dottern provar tre jackor och hänger tillbaka två av dem.', '3{着|ちゃく}{試着|しちゃく}して、2{着|ちゃく}はハンガーラックに{戻|もど}しました。')])
conv = ('Ni pratar om att handla på nätet och i butik.',
 ['Handlar du kläder på nätet eller i butik? Varför?', 'Hur ser du att en nätbutik är seriös?',
  'Har du eller någon du känner blivit lurad på nätet?', 'Vad gör du om ett pris är för bra för att vara sant?'])
v4(80, 'bluffsajter-och-riktiga-butiker', 'Bluffsajter och riktiga butiker', '{詐欺|さぎ}サイトと{本物|ほんもの}の{店|みせ}',
   'Lär dig känna igen en bluffsajt och förklara varför det kan vara tryggare att handla i en vanlig butik.',
   '{詐欺|さぎ}サイトを{見分|みわ}け、ふつうの{店|みせ}で{買|か}うほうが{安心|あんしん}な{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'handla', 'säkerhet'])
