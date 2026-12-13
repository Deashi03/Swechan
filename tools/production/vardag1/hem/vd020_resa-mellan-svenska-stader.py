import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.långfärdsbuss.1', defSv='En buss som kör långt, från en stad till en annan.',
    defJa='ある{都市|とし}から{別|べつ}の{都市|とし}まで、{長|なが}い{距離|きょり}を{走|はし}るバス。')
reading = ('Yuki ser mer av Sverige', [
 'Yuki har bott i huvudstaden Stockholm i ett år. Nu vill hon se mer av Sverige.',
 'Först gör hon en helgresa till Uppsala, en gammal universitetsstad. Det tar inte lång tid att ta tåget dit.',
 'Sedan åker hon till Göteborg, en stor kuststad på västkusten. Där bor hennes vän Jonas. Han säger att Stockholm, Göteborg och Malmö är Sveriges tre storstäder, men att många svenskar bor i småstäder.',
 'Jonas berättar också att Sverige har 25 landskap. – Jag kommer från Skåne, längst ner i söder, säger han. Vilket landskap ska du resa till nu?',
 'Yuki vill åka till Norrland. Det finns inrikesflyg, men på grund av flygskam vill hon inte flyga. En långfärdsbuss tar för lång tid, och att ta bilen är dyrt.',
 'Hon tar tåget norrut och sover en natt i en småstad på vägen. – Sverige är mycket större än jag trodde! säger hon.'],
 [ch('q1', 'detail', 'Var har Yuki bott i ett år?', ['I Stockholm', 'I Uppsala', 'I Göteborg', 'I Norrland'],
     'Yuki har bott i huvudstaden Stockholm i ett år.', 'ユキは{首都|しゅと}ストックホルムに1{年|ねん}{住|す}んでいます。'),
  ch('q2', 'detail', 'Hur åker Yuki till Uppsala?', ['Med tåget', 'Med flyg', 'Med bil', 'Med långfärdsbuss'],
     'Det tar inte lång tid att ta tåget dit.', '{列車|れっしゃ}で{行|い}きます。{時間|じかん}はあまりかかりません。'),
  tf('q3', 'detail', 'Enligt Jonas har Sverige fem storstäder.', False,
     'Han säger att Stockholm, Göteborg och Malmö är Sveriges tre storstäder, men att många svenskar bor i småstäder.', '{大都市|だいとし}は3つだと{言|い}っています。'),
  ch('q4', 'usage', 'Yuki vill inte flyga på grund av flygskam. Vad betyder det?', ['Hon tycker att det är fel att flyga, för att det är dåligt för klimatet.', 'Hon är rädd för att flyga.', 'Hon tycker att flyget är för dyrt.', 'Det finns inget flyg till Norrland.'],
     'Det finns inrikesflyg, men på grund av flygskam vill hon inte flyga.', '「flygskam」は、{飛行機|ひこうき}は{気候|きこう}に{悪|わる}いので{飛|と}ぶのはよくないと{感|かん}じる{気持|きも}ちです。'),
  tf('q5', 'inference', 'Resan till Norrland tar mer än en dag.', True,
     'Hon tar tåget norrut och sover en natt i en småstad på vägen.', '{途中|とちゅう}の{小|ちい}さな{町|まち}で{一泊|いっぱく}するので、1{日|にち}{以上|いじょう}かかります。')])
conv = ('Ni pratar om att resa mellan städer, i Sverige och i Japan.',
 ['Vilka svenska städer har du besökt eller vill du besöka?', 'Bor du i en storstad eller en småstad?',
  'Tar du hellre tåget, bilen eller flyget? Varför?', 'Finns det något som liknar landskap i Japan?'])
vd(20, 'resa-mellan-svenska-stader', 'Resa mellan svenska städer', 'スウェーデンの{都市間|としかん}の{旅|たび}',
   'Lär dig prata om olika sorters städer och delar av Sverige, och jämföra sätt att resa mellan dem.',
   'いろいろな{種類|しゅるい}の{町|まち}やスウェーデンの{地方|ちほう}について{話|はな}し、その{間|あいだ}を{移動|いどう}する{方法|ほうほう}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['resor', 'sverige'],
   factSources=[
    {'text': 'Uppsala universitet grundades 1477 och är Sveriges äldsta universitet.', 'source': 'Uppsala universitet (uu.se), ”Universitetets historia”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
    {'text': 'Stockholm, Göteborg och Malmö är Sveriges tre storstäder (storstadsområden).', 'source': 'SCB, Regionala indelningar: storstadsområden', 'checked': '2026-12-02', 'recheck': 'årligen'},
    {'text': 'Sverige har 25 landskap.', 'source': 'Nationalencyklopedin, uppslagsordet ”landskap”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
    {'text': 'Skåne är Sveriges sydligaste landskap.', 'source': 'Nationalencyklopedin, uppslagsordet ”Skåne”', 'checked': TODAY, 'recheck': 'aldrig'}])
