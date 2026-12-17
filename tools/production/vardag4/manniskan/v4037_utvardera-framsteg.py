import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Per och gitarren', [
 'Per är 46 år och arbetar på en bank. En kväll i januari sa han till sin fru: – Jag är medelålders nu. Mitt i livet. Är det inte dags att göra något nytt? Hon skrattade. – Är det en fyrtioårskris? frågade hon.',
 'Per tyckte inte det. Han ville bara lära sig spela gitarr, något han alltid hade drömt om. Han köpte en begagnad gitarr och började ta lektioner varje torsdag. Läraren gav honom en loggbok. – Skriv ner vad du övar och hur länge, sa hon.',
 'De första veckorna gick det fort. Han tog ett steg framåt varje vecka och kunde spela en ny låt. Men i mars märkte han att han stod och stampade. Hur mycket han än övade lät det inte bättre.',
 'I april var han sjuk i två veckor och övade inte alls. Efteråt kändes det som en tillbakagång. Han hade glömt flera saker. – Det är helt vanligt, sa läraren. Titta i loggboken.',
 'Per gjorde det. Han blickade tillbaka på januari, när han inte ens kunde hålla gitarren rätt. Nu kunde han spela tio låtar. – Du är på rätt väg, sa läraren. Per log. I medelåldern lär man sig kanske lite långsammare, tänkte han, men man lär sig.'],
 [ch('q1', 'detail', 'Vad ville Per lära sig?', ['Att spela gitarr', 'Att springa långt', 'Att laga mat', 'Att tala spanska'],
     'Han ville bara lära sig spela gitarr, något han alltid hade drömt om.', 'ペールはずっと{夢|ゆめ}だったギターを{習|なら}いたかったのです。'),
  ch('q2', 'usage', 'Vad betyder det att Per står och stampar i mars?', ['Han blev inte bättre.', 'Han dansade mycket.', 'Han var arg på läraren.', 'Han slutade spela.'],
     'Hur mycket han än övade lät det inte bättre.', '「stå och stampa」は{足踏|あしぶ}みすること、つまりいくら{練習|れんしゅう}しても{上達|じょうたつ}しないことです。'),
  tf('q3', 'detail', 'Per övade mycket när han var sjuk.', False,
     'I april var han sjuk i två veckor och övade inte alls.', '{病気|びょうき}の2{週間|しゅうかん}は{全|まった}く{練習|れんしゅう}しませんでした。'),
  ch('q4', 'detail', 'Varför fick Per en loggbok?', ['För att skriva ner vad han övar', 'För att skriva låtar', 'För att räkna pengar', 'För att skriva till sin fru'],
     '– Skriv ner vad du övar och hur länge, sa hon.', '{何|なに}をどのくらい{練習|れんしゅう}したかを{書|か}くためです。'),
  tf('q5', 'inference', 'Loggboken hjälpte Per att se att han hade blivit bättre.', True,
     'Nu kunde han spela tio låtar.', '{記録帳|きろくちょう}を{見|み}て{振|ふ}り{返|かえ}ると、1{月|がつ}にはできなかったのに{今|いま}は10{曲|きょく}{弾|ひ}けることが{分|わ}かりました。')])
conv = ('Ni pratar om att lära sig nya saker som vuxen och om att se sina framsteg.',
 ['Vad har du börjat lära dig som vuxen?', 'Har du någon gång stått och stampat? Vad gjorde du då?',
  'Tror du på fyrtioårskris? Varför eller varför inte?', 'Hur gör du för att se om du är på rätt väg?'])
v4(37, 'utvardera-framsteg', 'Utvärdera framsteg', '{進歩|しんぽ}を{評価|ひょうか}する',
   'Lär dig berätta om att lära sig något nytt som vuxen, beskriva framsteg och bakslag och se tillbaka på hur det har gått.',
   '{大人|おとな}になってから{何|なに}かを{新|あたら}しく{学|まな}ぶことについて{話|はな}し、{進歩|しんぽ}や{後退|こうたい}を{説明|せつめい}し、これまでを{振|ふ}り{返|かえ}れるようになります。',
   'B1', reading, conv, tags=['vardag', 'lärande', 'livet'])
