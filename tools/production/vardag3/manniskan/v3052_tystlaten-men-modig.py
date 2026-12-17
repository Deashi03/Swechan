import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kaxig.1', explanation={'sv': 'Den som är kaxig visar att man tycker att man är bra, på ett sätt som kan uppfattas som lite otrevligt, som om man vore bättre än andra. Ordet är vardagligt och används ofta om unga eller om idrottare. Det kan ibland vara positivt, när någon vågar ta plats, men oftast är det lite negativt.', 'ja': '「kaxig」は、{自分|じぶん}はすごいと{思|おも}っていることを、{少|すこ}し{失礼|しつれい}で、まるでほかの{人|ひと}より{上|うえ}だと{思|おも}っているように{受|う}け{取|と}られる{態度|たいど}で{見|み}せる{様子|ようす}です。くだけた{言葉|ことば}で、{若者|わかもの}やスポーツ{選手|せんしゅ}についてよく{使|つか}います。{堂々|どうどう}としているというよい{意味|いみ}のこともありますが、たいていは{少|すこ}し{否定的|ひていてき}です。'})
fix('s.lägga-om.1', usageNote={'sv': 'Lägga om är en stor och planerad ändring. Ändra på är vardagligt och kan gälla både stora och små ändringar. Att vänja sig av med något är att långsamt sluta med en vana.', 'ja': '「lägga om」は、{大|おお}きくて{計画的|けいかくてき}な{変更|へんこう}です。「ändra på」は{日常的|にちじょうてき}な{言|い}い{方|かた}で、{大|おお}きな{変更|へんこう}にも{小|ちい}さな{変更|へんこう}にも{使|つか}えます。「vänja sig av med」は、{習慣|しゅうかん}を{少|すこ}しずつやめることです。'}, synonyms=[{'senseId': 's.beteendeförändring.1', 'relation': 'near'}])
reading = ('Yuki på teaterkursen', [
 'Yuki har alltid varit tystlåten. På möten på jobbet säger hon nästan ingenting, och på fester står hon ofta för sig själv. Hennes kollegor tycker att hon är lite tillbakadragen.',
 'I höstas bestämde hon sig för att ändra på det. Hon började på en kurs i teater för att stärka sitt självförtroende. Första kvällen var hon så nervös att hon nästan gick hem.',
 'I gruppen fanns en ung man, Jonas, som var ganska kaxig. Han pratade mycket och skrattade högt åt de andra. Yuki trodde först att man måste vara som han. Men läraren sa: – Ni behöver inte bli någon annan. Det viktigaste är att acceptera sig själv.',
 'Yuki hade en vana som hon ville vänja sig av med: hon sa förlåt hela tiden, även när hon inte hade gjort något fel. Hon bestämde sig för att lägga om sitt sätt att prata och försökte säga ”tack” i stället. Ibland kunde hon falla tillbaka i den gamla vanan, men det hände mer och mer sällan.',
 'När hon blev nervös på scenen lärde hon sig att vänta ut känslan. Efter en minut gick den över. I december spelade gruppen teater för sina vänner, och Yuki sa flera meningar helt själv. Alla klappade.'],
 [ch('q1', 'detail', 'Hur är Yuki på möten på jobbet?', ['Hon säger nästan ingenting', 'Hon pratar mest av alla', 'Hon kommer alltid för sent', 'Hon skrattar högt'],
     'På möten på jobbet säger hon nästan ingenting, och på fester står hon ofta för sig själv.', 'ユキは{職場|しょくば}の{会議|かいぎ}ではほとんど{何|なに}も{言|い}わず、パーティーではよく{一人|ひとり}で{立|た}っています。'),
  ch('q2', 'usage', 'Varför kan man säga att Jonas är kaxig?', ['Han pratar mycket och skrattar högt åt andra', 'Han är tyst och blyg', 'Han hjälper alla i gruppen', 'Han kommer aldrig till kursen'],
     'Han pratade mycket och skrattade högt åt de andra.', '「kaxig」は{生意気|なまいき}で{偉|えら}そうな{様子|ようす}です。ヨナスはよくしゃべり、ほかの{人|ひと}を{大声|おおごえ}で{笑|わら}っていました。'),
  tf('q3', 'detail', 'Yuki slutade säga förlåt på en enda dag.', False,
     'Ibland kunde hon falla tillbaka i den gamla vanan, men det hände mer och mer sällan.', 'ときどき{元|もと}の{癖|くせ}に{戻|もど}りましたが、だんだん{少|すく}なくなりました。すぐにやめられたわけではありません。'),
  ch('q4', 'detail', 'Vad lärde sig Yuki att göra när hon var nervös?', ['Vänta tills känslan gick över', 'Gå hem', 'Säga förlåt', 'Prata snabbare'],
     'När hon blev nervös på scenen lärde hon sig att vänta ut känslan.', '{舞台|ぶたい}で{緊張|きんちょう}したとき、その{気持|きも}ちがおさまるまでじっと{待|ま}つことを{覚|おぼ}えました。'),
  tf('q5', 'inference', 'Kursen har hjälpt Yuki att våga mer.', True,
     'I december spelade gruppen teater för sina vänner, och Yuki sa flera meningar helt själv.', '12{月|がつ}には、ユキは{友達|ともだち}の{前|まえ}で{一人|ひとり}でいくつものせりふを{言|い}えました。')])
conv = ('Ni pratar om självförtroende och om att ändra vanor.',
 ['Är du mer tystlåten eller mer pratsam?', 'Vad kan stärka ens självförtroende?', 'Har du en vana som du vill vänja dig av med?',
  'Vad gör du när du blir nervös inför andra?'])
v3(52, 'tystlaten-men-modig', 'Tystlåten men modig', '{無口|むくち}だけど{勇敢|ゆうかん}',
   'Lär dig prata om självförtroende och personlighet, och om hur man långsamt ändrar en vana utan att ge upp.',
   '{自信|じしん}や{性格|せいかく}について、またあきらめずに{少|すこ}しずつ{習慣|しゅうかん}を{変|か}えていく{方法|ほうほう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['självbild', 'vanor', 'personlighet'])
