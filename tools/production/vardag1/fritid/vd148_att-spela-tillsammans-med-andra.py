import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Simon och spelföreningen', [
 'Simon är tjugo år och bor i Linköping. För ett år sedan gick han med i en spelförening. Föreningen träffas varje torsdag i en lokal i centrum. Där spelar man både datorspel och spel som man spelar runt ett bord.',
 'Två gånger om året ordnar föreningen ett lan. Då tar alla med sig sina datorer och spelar hela helgen. Många sover bara några timmar. – Det är som en stor fest, säger Simon.',
 'Simon har också börjat streama när han spelar. Han är ingen känd streamare, men ungefär trettio tittare brukar vara med. De skriver frågor till honom, och han svarar medan han spelar. Hans avatar är en blå katt med solglasögon.',
 'I våras hade föreningen en tävling. Den som vann fick åka till en stor turnering i Stockholm. Innan tävlingen läste Simon mycket på spelets forum för att bli bättre. Men det räckte inte hela vägen: Simon kom tvåa.',
 '– Vill du bli proffs? frågar hans mamma. Simon skrattar. – Nej, det är svårt att leva på att spela. Men jag tycker om människorna i föreningen.'],
 [ch('q1', 'detail', 'När träffas spelföreningen?', ['Varje torsdag', 'Varje helg', 'Två gånger om året', 'Varje kväll'],
     'Föreningen träffas varje torsdag i en lokal i centrum.', 'ゲームサークルは{毎週|まいしゅう}{木曜日|もくようび}に{町|まち}の{中心|ちゅうしん}にある{部屋|へや}で{集|あつ}まります。'),
  ch('q2', 'usage', 'Vad gör man på ett lan?', ['Man tar med sin dator och spelar med andra', 'Man tittar på en streamare', 'Man skriver frågor på ett forum', 'Man tränar för att bli proffs'],
     'Då tar alla med sig sina datorer och spelar hela helgen.', 'ランパーティーでは、みんなが{自分|じぶん}のパソコンを{持|も}ってきて、{週末|しゅうまつ}ずっとゲームをします。'),
  tf('q3', 'detail', 'Simon har över hundra tittare när han streamar.', False,
     'Han är ingen känd streamare, men ungefär trettio tittare brukar vara med.', 'シモンの{配信|はいしん}を{見|み}る{人|ひと}は、だいたい30{人|にん}です。'),
  ch('q4', 'inference', 'Varför fick Simon inte åka till turneringen i Stockholm?', ['Han vann inte tävlingen', 'Han var sjuk', 'Han ville inte åka', 'Han hade ingen dator'],
     'Den som vann fick åka till en stor turnering i Stockholm.', 'ストックホルムの{大会|たいかい}に{行|い}けるのは{優勝者|ゆうしょうしゃ}だけで、シモンは2{位|い}でした。'),
  tf('q5', 'inference', 'Simon vill bli proffs.', False,
     '– Nej, det är svårt att leva på att spela.', 'シモンは、ゲームで{生活|せいかつ}するのは{難|むずか}しいと{言|い}って、プロになりたいとは{思|おも}っていません。')])
conv = ('Ni pratar om spel och om att träffa andra som tycker om samma sak.',
 ['Är du med i en förening? Vad gör ni där?', 'Tittar du på någon streamare? Varför tycker du om hen?',
  'Vilken avatar har du, eller vilken skulle du vilja ha?', 'Skulle du vilja vara proffs på något? På vad?'])
vd(148, 'att-spela-tillsammans-med-andra', 'Att spela tillsammans med andra', '{仲間|なかま}と{一緒|いっしょ}にゲームをする',
   'Lär dig att berätta om spel som man spelar tillsammans med andra, på plats och på nätet, och om tävlingar för spelare.',
   '{仲間|なかま}と{一緒|いっしょ}に、{同|おな}じ{場所|ばしょ}やインターネットでするゲームや、プレーヤーのための{大会|たいかい}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'datorspel'])
