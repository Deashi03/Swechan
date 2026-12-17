import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.kortison.1',
    defSv='Ett läkemedel som minskar inflammation, till exempel vid eksem eller allergi.',
    defJa='{湿疹|しっしん}やアレルギーなどの{炎症|えんしょう}を{抑|おさ}える{薬|くすり}。',
    examples=[{'sv': 'Han fick kortison mot sin allergi.', 'ja': '{彼|かれ}はアレルギーのためにステロイドをもらいました。'},
              {'sv': 'Läkaren skrev ut kortison i tablettform.', 'ja': '{医師|いし}はステロイドの{錠剤|じょうざい}を{処方|しょほう}しました。'}],
    explanation={'sv': 'Kortison är ett läkemedel som liknar ett hormon som kroppen själv gör. Det minskar inflammation och kan ges som kräm, spray, tabletter eller sprutor. Det hjälper mot många sjukdomar, som eksem, allergi och reumatism. Starkt kortison under lång tid kan ge biverkningar, så man ska följa läkarens råd noga.',
                 'ja': '「kortison」は、{体|からだ}が{自分|じぶん}で{作|つく}るホルモンに{似|に}た{薬|くすり}です。{炎症|えんしょう}を{抑|おさ}え、クリーム・スプレー・{錠剤|じょうざい}・{注射|ちゅうしゃ}などの{形|かたち}で{使|つか}います。{湿疹|しっしん}・アレルギー・リウマチなど、{多|おお}くの{病気|びょうき}に{効|き}きます。{強|つよ}いステロイドを{長|なが}く{使|つか}うと{副作用|ふくさよう}が{出|で}ることがあるので、{医者|いしゃ}の{助言|じょげん}をよく{守|まも}るべきです。'})
reading = ('Skåpet i badrummet', [
 'Anna städar skåpet i badrummet. Där står flaskor och tuber från flera år. Hon läser på varje förpackning och lägger dem i olika högar.',
 'Först hittar hon sin egen kortisonkräm. Hon har eksem på händerna på vintern. Läkaren har sagt att hon ska applicera ett tunt lager på kvällen, högst en vecka i taget. – Det är en lokal behandling, sa läkaren. Krämen verkar bara där du smörjer den.',
 'Sedan hittar hon en gel som kyler. Den köpte hon när sonen Oskar hade slagit i knät. Bredvid ligger mannens nässpray, som han tar när han är förkyld och täppt i näsan. Han har också kortison i tablettform mot sin allergi, men bara på våren.',
 'Mammas tabletter ligger också där. Mamma har underfunktion i sköldkörteln och tar en tablett varje morgon. Hon har glömt dem här efter sitt besök i julas.',
 'Plötsligt kommer lilla Elsa in och puttar ner en tub på golvet. Anna skrattar och lägger den högst upp. På insidan av skåpdörren sitter en lapp om AKUT-testet. Den har suttit där sedan Anna gick en kurs i första hjälpen.'],
 [ch('q1', 'detail', 'Varför har Anna en kortisonkräm?', ['Hon har eksem på händerna.', 'Hon har slagit i knät.', 'Hon är täppt i näsan.', 'Hon har allergi.'],
     'Hon har eksem på händerna på vintern.', 'アンナは{冬|ふゆ}に{手|て}に{湿疹|しっしん}ができるからです。'),
  ch('q2', 'usage', 'Vad betyder det att behandlingen är lokal?', ['Krämen verkar bara där man smörjer den.', 'Krämen kommer från en lokal butik.', 'Krämen verkar i hela kroppen.', 'Krämen är gratis.'],
     'Krämen verkar bara där du smörjer den.', '「lokal」な{治療|ちりょう}とは、{塗|ぬ}った{場所|ばしょ}だけに{効|き}く{治療|ちりょう}のことです。'),
  tf('q3', 'detail', 'Mannen tar kortison mot sin allergi hela året.', False,
     'Han har också kortison i tablettform mot sin allergi, men bara på våren.', '{夫|おっと}がアレルギーのステロイドを{飲|の}むのは{春|はる}だけです。'),
  ch('q4', 'inference', 'Varför ligger mammas tabletter i Annas skåp?', ['Mamma glömde dem när hon hälsade på.', 'Anna har underfunktion i sköldkörteln.', 'Oskar behöver dem.', 'Läkaren gav dem till Anna.'],
     'Hon har glömt dem här efter sitt besök i julas.', 'お{母|かあ}さんはクリスマスに{来|き}たとき、{薬|くすり}を{忘|わす}れていきました。'),
  tf('q5', 'detail', 'Elsa puttar ner en tub på golvet.', True,
     'Plötsligt kommer lilla Elsa in och puttar ner en tub på golvet.', 'エルサはチューブを{軽|かる}く{押|お}して{床|ゆか}に{落|お}としました。')])
conv = ('Ni pratar om mediciner hemma och om hur man använder dem.',
 ['Vilka mediciner har du hemma?', 'Hur ofta går du igenom dina mediciner och kastar gamla?',
  'Läser du alltid vad som står på förpackningen?', 'Har du gått en kurs i första hjälpen? Vad lärde du dig?'])
v4(182, 'salvor-kramer-och-nasspray', 'Salvor, krämer och nässpray', '{軟膏|なんこう}、クリーム、{点鼻薬|てんびやく}',
   'Lär dig förstå hur man använder krämer, geler och sprayer och vad som står på förpackningen.',
   'クリーム・ジェル・スプレーの{使|つか}い{方|かた}や、{箱|はこ}に{書|か}いてあることを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'läkemedel'])
