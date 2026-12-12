import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.avvikelse.1', examples=[
 {'sv': 'Provet visade ingen avvikelse.', 'ja': '{検査|けんさ}では{異常|いじょう}は{見|み}られませんでした。'},
 {'sv': 'Bilden visade en liten avvikelse som läkaren vill undersöka mer.', 'ja': '{画像|がぞう}で{小|ちい}さな{異常|いじょう}が{見|み}つかったので、{医者|いしゃ}はもっと{調|しら}べたいと{思|おも}っています。'}],
 explanation={
 'sv': 'En avvikelse är något som inte följer det vanliga mönstret. I vården betyder det att ett prov, en bild eller en undersökning visar något annat än det normala. Att läkaren hittar en avvikelse betyder inte att man är allvarligt sjuk, men det kan behöva undersökas mer. Om läkaren inte hittar någon avvikelse är det alltså goda nyheter.',
 'ja': '「avvikelse」は、ふつうのパターンに{当|あ}てはまらないものです。{医療|いりょう}では、{検査|けんさ}・{画像|がぞう}・{診察|しんさつ}で{正常|せいじょう}とは{違|ちが}うものが{見|み}つかったことを{意味|いみ}します。{異常|いじょう}が{見|み}つかっても{重|おも}い{病気|びょうき}とは{限|かぎ}りませんが、さらに{調|しら}べる{必要|ひつよう}があるかもしれません。つまり、{医者|いしゃ}が{異常|いじょう}を{見|み}つけなければ、よい{知|し}らせです。'})
reading = ('Vad blir en toppnyhet?', [
 'Varje dag måste en redaktion välja bland många nyheter. Vissa blir toppnyheter, andra nedprioriterar man eller tar inte med alls. Men hur väljer man?',
 'En nyhet ska vara aktuell. Det som hände i förra veckan är ofta redan gammalt. Den ska också vara angelägen, alltså viktig för läsarna. Ett beslut om skolor eller bostäder gäller många människor och är därför av allmänintresse. Det betyder att allmänheten har rätt att veta om det.',
 'Journalister säger ofta att en nyhet är en avvikelse från det normala. Om tågen går i tid är det ingen nyhet. Om alla tåg står stilla en hel dag blir det en nyhet. Ju större avvikelsen är, desto högre är nyhetsvärdet.',
 'Dramatiska händelser får också stor uppmärksamhet, till exempel en brand eller en olycka. Ibland gör en tidning en sensation av något som egentligen är ganska litet. Då får läsarna en bild av världen som inte stämmer.',
 'Därför måste redaktionen tänka efter. En dramatisk nyhet är inte alltid den viktigaste. Ibland är det rätt att nedprioritera en spännande händelse och i stället göra en lugn men angelägen fråga till dagens toppnyhet.'],
 [ch('q1', 'detail', 'Varför är ett beslut om skolor av allmänintresse?', ['Det gäller många människor', 'Det är dramatiskt', 'Det hände i går', 'Det är en sensation'],
     'Ett beslut om skolor eller bostäder gäller många människor och är därför av allmänintresse.', '{学校|がっこう}や{住宅|じゅうたく}についての{決定|けってい}は{多|おお}くの{人|ひと}に{関係|かんけい}があるので、{社会|しゃかい}{一般|いっぱん}の{関心事|かんしんじ}です。'),
  ch('q2', 'usage', 'Vilken händelse är en avvikelse från det normala?', ['Alla tåg står stilla en hel dag', 'Tågen går i tid', 'Det regnar i november', 'Butikerna öppnar på morgonen'],
     'Om alla tåg står stilla en hel dag blir det en nyhet.', '{一日中|いちにちじゅう}すべての{電車|でんしゃ}が{止|と}まるのは、ふつうではないことなので、ニュースになります。'),
  tf('q3', 'inference', 'En händelse från förra veckan är ofta inte aktuell längre.', True,
     'Det som hände i förra veckan är ofta redan gammalt.', '{先週|せんしゅう}{起|お}きたことは、もう{古|ふる}いことが{多|おお}いです。'),
  tf('q4', 'detail', 'Enligt texten är en dramatisk nyhet alltid den viktigaste.', False,
     'En dramatisk nyhet är inte alltid den viktigaste.', '{劇的|げきてき}なニュースがいつもいちばん{大事|だいじ}だとはかぎりません。'),
  ch('q5', 'usage', 'Vad händer när en tidning gör en sensation av något litet?', ['Läsarna får en bild av världen som inte stämmer', 'Nyheten blir mindre', 'Ingen läser tidningen', 'Redaktionen nedprioriterar nyheten'],
     'Då får läsarna en bild av världen som inte stämmer.', '{読者|どくしゃ}は、{事実|じじつ}と{合|あ}わない{世界|せかい}のイメージを{持|も}ってしまいます。')])
conv = ('Ni pratar om vilka nyheter som är viktigast.',
 ['Vilken var den senaste toppnyheten som du kommer ihåg?', 'Vilka frågor är mest angelägna i ditt land just nu?',
  'Tycker du att nyheterna gör sensationer av för mycket? Ge ett exempel.', 'Vilka nyheter tycker du att redaktionerna nedprioriterar för ofta?'])
gk(180, 'vad-blir-en-toppnyhet', 'Vad blir en toppnyhet?', '{何|なに}がトップニュースになるのか',
   'Lär dig hur redaktioner bestämmer vilka nyheter som är viktigast, och diskutera skillnaden mellan det som är viktigt och det som bara är spännande.',
   '{編集部|へんしゅうぶ}がどのニュースをいちばん{大事|だいじ}だと{決|き}めるのかを{学|まな}び、{本当|ほんとう}に{大事|だいじ}なことと、ただ{面白|おもしろ}いだけのことの{違|ちが}いについて{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['medier', 'nyheter', 'journalistik'])
