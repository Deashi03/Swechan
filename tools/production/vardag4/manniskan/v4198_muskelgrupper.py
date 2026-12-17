import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Kenji tränar på gym', [
 'Kenji sitter vid datorn hela dagarna och har ofta ont i ryggen. Därför har han köpt ett kort på gymmet och bokat en timme med en tränare, Elin.',
 '– Vi börjar med de stora muskelgrupperna, säger Elin. Ben, rygg och bröst. De gör mest för kroppen. Först får Kenji göra knäböj. – Du känner det i lårmusklerna och sätesmusklerna, eller hur? Kenji nickar. Det känns redan.',
 'Sedan ligger han på golvet och trycker upp sig. Det tränar bröstmusklerna och tricepsen på baksidan av armen. Efter det lyfter han en vikt med böjd arm. – Där jobbar bicepsen, säger Elin.',
 'Till sist är det rygg och mage. – Starka magmuskler och ryggmuskler skyddar ryggen, förklarar Elin. Spänn magen när du lyfter något, både här och hemma.',
 'Nästa dag har Kenji ont nästan överallt, till och med i vadmuskeln. Han skriver till Elin. Hon svarar: ”Det är normalt. Det betyder att musklerna har arbetat. Vi ses på torsdag!”'],
 [ch('q1', 'detail', 'Varför börjar Kenji träna?', ['Han har ofta ont i ryggen.', 'Han vill bli tränare.', 'Han har fått ett kort i present.', 'Han ska springa ett lopp.'],
     'Kenji sitter vid datorn hela dagarna och har ofta ont i ryggen.', 'ケンジは{一日中|いちにちじゅう}パソコンの{前|まえ}に{座|すわ}っていて、よく{腰|こし}や{背中|せなか}が{痛|いた}くなります。'),
  ch('q2', 'detail', 'Vilka muskler tränar man när man trycker upp sig från golvet?', ['Bröstmusklerna och tricepsen', 'Lårmusklerna', 'Vadmusklerna', 'Sätesmusklerna'],
     'Det tränar bröstmusklerna och tricepsen på baksidan av armen.', '{床|ゆか}から{体|からだ}を{押|お}し{上|あ}げると、{胸筋|きょうきん}と{上腕三頭筋|じょうわんさんとうきん}が{鍛|きた}えられます。'),
  tf('q3', 'detail', 'Bicepsen arbetar när man lyfter en vikt med böjd arm.', True,
     '– Där jobbar bicepsen, säger Elin.', '{腕|うで}を{曲|ま}げて{重|おも}りを{持|も}ち{上|あ}げると、{上腕二頭筋|じょうわんにとうきん}が{働|はたら}きます。'),
  ch('q4', 'usage', 'Vad menar Elin med ”Spänn magen”?', ['Gör magmusklerna hårda och starka.', 'Ät mindre.', 'Andas in djupt.', 'Ligg på magen.'],
     'Spänn magen när du lyfter något, både här och hemma.', '「spänna」は、{動|うご}かずに{筋肉|きんにく}を{硬|かた}く{強|つよ}くすること、つまりお{腹|なか}に{力|ちから}を{入|い}れることです。'),
  tf('q5', 'inference', 'Elin tycker att det är farligt att ha ont dagen efter.', False,
     'Det betyder att musklerna har arbetat.', 'エリンは、{次|つぎ}の{日|ひ}に{筋肉|きんにく}が{痛|いた}いのはふつうのことだと{言|い}っています。')])
conv = ('Ni pratar om träning och om kroppens muskler.',
 ['Hur tränar du? Vilka muskelgrupper tränar du mest?', 'Har du haft ont i musklerna dagen efter träning?',
  'Vad gör du för att inte få ont i ryggen?', 'Är det vanligt att gå på gym i Japan?'])
v4(198, 'muskelgrupper', 'Muskelgrupper', '{筋肉群|きんにくぐん}',
   'Lär dig namnen på kroppens stora muskler och förstå vad en tränare säger på gymmet.',
   '{体|からだ}の{大|おお}きな{筋肉|きんにく}の{名前|なまえ}を{覚|おぼ}え、ジムでトレーナーが{言|い}うことを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'kroppen', 'träning'])
