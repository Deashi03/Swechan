import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.omtänksamhet.1', defSv='Att tänka på andra och på vad de behöver.', defJa='ほかの{人|ひと}のことや、その{人|ひと}に{必要|ひつよう}なことを{考|かんが}えること。')

reading = ('Små saker som betyder mycket', [
 'Mormor och morfar har varit gifta i femtio år. Mormor känner stor tacksamhet. På deras bröllopsdag skrev hon på ett kort: Tack för att du finns.',
 '– Jag värdesätter att han alltid lyssnar, säger hon. Hon känner sig sedd när han frågar om hennes dag. Han tar hänsyn till att hon är trött på kvällarna.',
 'Morfars omtänksamhet syns varje dag. Han ser på mormor med ömhet, och hans röst är ömsint. Ibland är det bara en liten gest, som en kopp te.',
 'På söndagar får mormor frukost på sängen. Morfar plockar blommor i trädgården på sommaren och gör en blombukett. Han pysslade om mormor när hon var sjuk, och han masserar hennes fötter.',
 '– Tack, säger morfar när mormor berömmer honom. Varje dag visar de varandra att de bryr sig. Mormor säger att hjälp är morfars kärleksspråk.'],
 [ch('q1', 'detail', 'Vad skrev mormor på kortet?', ['Tack för att du finns', 'Grattis på födelsedagen', 'Förlåt', 'Välkommen hem'],
     'På deras bröllopsdag skrev hon på ett kort: Tack för att du finns.', '{結婚記念日|けっこんきねんび}に、カードに「いてくれてありがとう」と{書|か}きました。'),
  tf('q2', 'detail', 'Morfar tar hänsyn till att mormor är trött på kvällarna.', True,
     'Han tar hänsyn till att hon är trött på kvällarna.', 'おじいさんは、おばあさんが{夜|よる}は{疲|つか}れていることに{配慮|はいりょ}しています。'),
  ch('q3', 'usage', 'Vad är en liten gest i texten?', ['En kopp te', 'Femtio år av äktenskap', 'Ett stort bröllop', 'En resa till Japan'],
     'Ibland är det bara en liten gest, som en kopp te.', '「en liten gest」は、{気|き}にかけていることを{示|しめ}すちょっとした{行|おこな}いで、たとえば{一杯|いっぱい}のお{茶|ちゃ}です。'),
  ch('q4', 'detail', 'Vad gör morfar på sommaren?', ['Han plockar blommor och gör en blombukett', 'Han reser till havet', 'Han lagar frukost varje dag', 'Han målar huset'],
     'Morfar plockar blommor i trädgården på sommaren och gör en blombukett.', '{夏|なつ}には{庭|にわ}で{花|はな}を{摘|つ}んで{花束|はなたば}を{作|つく}ります。'),
  tf('q5', 'inference', 'Morfar visar sin kärlek mest genom att hjälpa mormor.', True,
     'Mormor säger att hjälp är morfars kärleksspråk.', 'おばあさんは、{手伝|てつだ}うことがおじいさんの{愛|あい}の{伝|つた}え{方|かた}だと{言|い}っています。'),
 ])
conv = ('Ni pratar om hur man visar omtanke och uppskattning.',
 ['Hur visar du att du uppskattar någon?', 'När kände du dig sedd senast?',
  'Vilken liten gest betyder mycket för dig?', 'Ger man blommor i Japan? När i så fall?'])
v2(166, 'sma-saker-som-betyder-mycket', 'Omtanke och uppskattning', '{思|おも}いやりと{感謝|かんしゃ}',
   'Lär dig säga att du uppskattar någon och berätta hur människor visar omtanke och kärlek i små saker.',
   '{誰|だれ}かに{感謝|かんしゃ}していると{伝|つた}え、{人|ひと}がちょっとしたことで{思|おも}いやりや{愛情|あいじょう}をどう{示|しめ}すかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'känslor', 'familj'])
