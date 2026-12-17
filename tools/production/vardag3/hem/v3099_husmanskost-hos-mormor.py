import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En vecka med husmanskost', [
 'Yuki bor en termin hos Annas mormor i Västerås. Mormor lagar husmanskost nästan varje dag. – Det är gammaldags mat, säger hon, men den är god och billig.',
 'På måndagen blir det falukorv i skivor med stuvade makaroner. Mormor stuvar makaronerna i en tjock sås av mjölk. Yuki tycker att det smakar lite som mat från hennes skola i Japan.',
 'På tisdagen gör de pytt i panna av potatis, kött och lök från helgen. Varje person får ett stekt ägg ovanpå. På onsdagen river Yuki rå potatis till raggmunk. Mormor steker dem och serverar dem med fläsk och lingon.',
 'Torsdagen är kall och grå. Då puttrar en kalops på spisen hela eftermiddagen. Hela köket luktar gott av nötkött och lök. Till kalopsen äter de kokt potatis.',
 'På fredagen är Yuki med och rullar köttfärs i blad av kål. – Kåldolmar tar tid, men det är värt det, säger mormor. Till sist kokar hon en stor kålrot och gör mos av den. – Nu kan du laga svensk husmanskost själv, säger hon och ler.'],
 [ch('q1', 'detail', 'Vad äter de till falukorven på måndagen?', ['Stuvade makaroner', 'Raggmunk', 'Kokt potatis', 'Mos av kålrot'],
     'På måndagen blir det falukorv i skivor med stuvade makaroner.', '{月曜日|げつようび}は、{輪切|わぎ}りのファールコルヴとマカロニのクリーム{煮|に}です。'),
  tf('q2', 'detail', 'Raggmunk gör man av rå potatis.', True,
     'På onsdagen river Yuki rå potatis till raggmunk.', 'ラッグムンクはすりおろした{生|なま}のじゃがいもで{作|つく}ります。'),
  ch('q3', 'usage', 'Vad menar mormor när hon säger att maten är ”gammaldags”?', ['Man har lagat den så länge.', 'Den är inte god längre.', 'Den är ny och modern.', 'Den är dyr att laga.'],
     '– Det är gammaldags mat, säger hon, men den är god och billig.', '「gammaldags」は{昔|むかし}ながらのという{意味|いみ}で、{昔|むかし}から{作|つく}られてきた{料理|りょうり}だということです。'),
  ch('q4', 'inference', 'Varför lagar mormor kalops just på torsdagen?', ['Det är en kall dag, och kalops passar då.', 'Hon har ingen tid.', 'Yuki vill äta fisk.', 'Det är hennes födelsedag.'],
     'Torsdagen är kall och grå.', '{寒|さむ}い{日|ひ}なので、じっくり{煮込|にこ}んだ{温|あたた}かい{料理|りょうり}がちょうどいいのです。'),
  tf('q5', 'inference', 'Kåldolmar går snabbt att laga.', False,
     '– Kåldolmar tar tid, men det är värt det, säger mormor.', 'おばあちゃんはロールキャベツは{時間|じかん}がかかると{言|い}っています。')])
conv = ('Ni pratar om vardagsmat i Sverige och i Japan.',
 ['Vilken svensk husmanskost har du ätit? Vad tyckte du?', 'Vilken japansk vardagsmat skulle du kalla gammaldags?', 'Finns det en rätt i Japan som liknar kåldolmar eller pytt i panna?', 'Vad lagar du när du vill äta något billigt och gott?'])
v3(99, 'husmanskost-hos-mormor', 'Husmanskost hos mormor', 'おばあちゃんの{家庭料理|かていりょうり}',
   'Lär dig känna igen vanliga svenska husmansrätter, berätta vad de innehåller och prata om enkel och traditionell vardagsmat.',
   'スウェーデンのよくある{家庭料理|かていりょうり}を{知|し}り、{材料|ざいりょう}を{説明|せつめい}して、シンプルで{伝統的|でんとうてき}な{日常|にちじょう}の{食事|しょくじ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'husmanskost'])
