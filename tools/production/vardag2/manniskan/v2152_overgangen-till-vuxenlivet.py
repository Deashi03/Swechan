import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.id-kort.1', examples=[{'sv': 'Jag har alltid mitt id-kort med mig.', 'ja': 'いつもIDカードを{持|も}ち{歩|ある}いています。'}])

reading = ('Maja blir vuxen', [
 'Nu har Maja fyllt 18. Vuxenlivet kommer allt närmare. Länge kändes vuxenvärlden långt borta, men nu är hon myndig, och det känns både roligt och lite svårt.',
 'Som myndig får Maja bestämma mycket mer själv. När hon går ut på stan måste hon ofta visa sitt id-kort, eftersom många ställen har en åldersgräns.',
 'Maja vill också ta körkort. Hon har fått övningsköra med sin pappa Lars sedan hon var sexton, men hon tar också lektioner på en körskola. Uppkörningen är om två veckor, och hon är nervös.',
 'Hennes morfar Nils frågar ofta om hennes framtidsplaner. Maja står vid ett vägskäl. Ska hon börja plugga direkt, eller ska hon jobba ett år först?',
 'Nu har hon bestämt sig: hon ska jobba i Norge ett år och sedan plugga i Umeå. När hon städar sitt rum hittar mamma Ida en gammal skallra i en låda. – Den hade du när du var bebis, säger Ida och skrattar.',
 'Det blir konstigt att lämna sitt barndomshem. Men Ida och Lars säger att hon alltid är välkommen hem.'],
 [ch('q1', 'detail', 'Varför måste Maja ofta visa sitt id-kort?', ['Många ställen har en åldersgräns', 'Hon har tappat sitt körkort', 'Hon ska ha uppkörning', 'Hon ska flytta till Norge'],
     'När hon går ut på stan måste hon ofta visa sitt id-kort, eftersom många ställen har en åldersgräns.', '{年齢制限|ねんれいせいげん}のある{場所|ばしょ}が{多|おお}いからです。'),
  tf('q2', 'usage', 'När man övningskör kör man bil för att lära sig inför körkortet.', True,
     'Hon har fått övningsköra med sin pappa Lars sedan hon var sexton, men hon tar också lektioner på en körskola.', '「övningsköra」は{免許|めんきょ}を{取|と}るための{運転|うんてん}の{練習|れんしゅう}です。'),
  ch('q3', 'detail', 'Vad ska Maja göra först efter gymnasiet?', ['Jobba i Norge ett år', 'Börja plugga i Umeå', 'Bo kvar i sitt barndomshem', 'Gå på körskola i Norge'],
     'Nu har hon bestämt sig: hon ska jobba i Norge ett år och sedan plugga i Umeå.', 'まず1{年|ねん}ノルウェーで{働|はたら}き、そのあとウメオで{勉強|べんきょう}します。'),
  ch('q4', 'detail', 'Vad hittar Ida i en låda?', ['En gammal skallra', 'Majas id-kort', 'Ett gammalt körkort', 'En karta över Norge'],
     'När hon städar sitt rum hittar mamma Ida en gammal skallra i en låda.', '{部屋|へや}を{片付|かたづ}けていると、お{母|かあ}さんのイーダが{引|ひ}き{出|だ}しの{中|なか}に{古|ふる}いガラガラを{見|み}つけます。'),
  tf('q5', 'inference', 'Maja har redan klarat uppkörningen.', False,
     'Uppkörningen är om två veckor, och hon är nervös.', '{技能試験|ぎのうしけん}は2{週間後|しゅうかんご}なので、まだ{受|う}けていません。'),
 ])
conv = ('Ni pratar om övergången från ungdom till vuxenliv.',
 ['När kände du dig vuxen för första gången?', 'När blir man myndig i Japan, och vad får man göra då?',
  'Vad tycker du om att jobba ett år efter gymnasiet innan man pluggar?', 'Hur kändes det att lämna ditt barndomshem?'])
v2(152, 'overgangen-till-vuxenlivet', 'Övergången till vuxenlivet', '{大人|おとな}への{移行|いこう}',
   'Lär dig prata om att bli vuxen: att ta körkort, flytta hemifrån och berätta om dina planer för framtiden.',
   '{運転免許|うんてんめんきょ}を{取|と}ること、{実家|じっか}を{出|で}ること、{将来|しょうらい}の{計画|けいかく}など、{大人|おとな}になることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['ungdom', 'vuxenliv', 'livsfaser'])
