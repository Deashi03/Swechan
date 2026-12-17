import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.spika.1', examples=[{'sv': 'Han spikar fast brädan.', 'ja': '{彼|かれ}は{板|いた}を{釘|くぎ}で{留|と}めます。'}])
reading = ('Erik lagar saker', [
 'Erik tycker om att laga saker själv. I förrådet har han en stor verktygslåda med alla verktyg man behöver.',
 'Först ska han sätta upp ett skåp i badrummet. Han borrar hål i väggen med borren och sätter i pluggar. Sedan skruvar han fast skåpet med skruvar och en skruvmejsel.',
 'Aiko vill hänga upp en tavla. Erik slår in en spik med hammaren. – I trä kan man spika, men i betong måste man borra, säger han.',
 'Sedan sätter de ihop ett nytt bord. Erik läser inte papperet som följer med. Efter en timme har han tre skruvar över. – Läs först nästa gång! säger Aiko och skrattar.',
 'Aiko har också en gammal duk av linne med ett litet hål i. Hon syr igen hålet. – Nu är den fin igen, säger hon.',
 'Men när tvättmaskinen går sönder ringer de efter hjälp. – Vissa saker kan man inte laga själv, säger Erik.'],
 [ch('q1', 'detail', 'Var har Erik sina verktyg?', ['I en verktygslåda i förrådet', 'I köket', 'Hos grannen', 'I bilen'],
     'I förrådet har han en stor verktygslåda med alla verktyg man behöver.', '{物置|ものおき}の{大|おお}きな{工具箱|こうぐばこ}に{入|い}れています。'),
  ch('q2', 'detail', 'Vad gör Erik innan han skruvar fast skåpet?', ['Han borrar hål och sätter i pluggar.', 'Han spikar fast det.', 'Han läser papperet.', 'Han ringer efter hjälp.'],
     'Han borrar hål i väggen med borren och sätter i pluggar.', 'ドリルで{壁|かべ}に{穴|あな}をあけて、アンカーを{入|い}れます。'),
  ch('q3', 'usage', 'Enligt Erik, när måste man borra?', ['När väggen är av betong', 'När väggen är av trä', 'När man hänger upp en tavla', 'När man inte har en hammare'],
     'I trä kan man spika, men i betong måste man borra, säger han.', '{木|き}なら{釘|くぎ}を{打|う}てますが、コンクリートならドリルで{穴|あな}をあけなければなりません。'),
  tf('q4', 'detail', 'Aiko syr igen hålet i duken.', True,
     'Hon syr igen hålet.', 'アイコはリネンのテーブルクロスを{穴|あな}を{縫|ぬ}ってふさぎます。'),
  tf('q5', 'inference', 'Erik läste papperet innan han satte ihop bordet.', False,
     'Erik läser inte papperet som följer med.', '{説明書|せつめいしょ}を{読|よ}まなかったので、ねじが3{本|ぼん}{余|あま}りました。')])
conv = ('Ni pratar om att laga saker hemma: verktyg, att sätta ihop möbler och vad man gör själv eller ber någon annan göra.',
 ['Lagar du saker själv?', 'Vilka verktyg har du hemma?',
  'Läser du bruksanvisningen innan du sätter ihop en möbel?', 'Vad är det svåraste du har lagat?'])
vd(53, 'sma-reparationer-hemma', 'Små reparationer hemma', '{家|いえ}での{小|ちい}さな{修理|しゅうり}',
   'Lär dig prata om verktyg och berätta hur du lagar och sätter upp saker hemma.',
   '{工具|こうぐ}について{話|はな}し、{家|いえ}で{物|もの}を{直|なお}したり{取|と}り{付|つ}けたりする{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['hemmet', 'verktyg'])
