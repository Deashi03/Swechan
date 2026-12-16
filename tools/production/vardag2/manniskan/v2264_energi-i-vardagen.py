import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Karins lista', [
 'Förra hösten fick Karin ett nytt jobb. Hon brukade jobba över flera kvällar i veckan och hade nästan ingen fritid. Till slut var hennes energinivå väldigt låg, och hon var trött redan på morgonen.',
 'Hon förstod att det fanns en obalans i hennes liv: för mycket jobb och för lite vila. Hon ville ha bättre balans mellan arbete och fritid, men hon visste inte hur.',
 'En kollega gav henne ett råd. Karin skrev en lista med energitjuvar och energikällor. Långa möten och mejl på kvällen tog mycket energi. Promenader, vänner och hennes gamla hobby, att måla, gav energi.',
 'Nu svarar Karin inte på mejl efter klockan sex. Hon tar en mikropaus varje timme, sträcker på sig och tittar ut genom fönstret. På lunchen går hon en kort promenad i parken.',
 'Det går inte perfekt varje vecka. – Jag mår någorlunda bra nu, säger hon, och det är mycket bättre än förra hösten. Hon har också börjat måla igen på söndagarna.'],
 [ch('q1', 'detail', 'Vad gjorde Karin ofta förra hösten?', ['Hon jobbade över på kvällarna', 'Hon reste mycket', 'Hon målade varje dag', 'Hon studerade'],
     'Hon brukade jobba över flera kvällar i veckan och hade nästan ingen fritid.', '{週|しゅう}に{何晩|なんばん}も{残業|ざんぎょう}していて、{自由|じゆう}な{時間|じかん}がほとんどありませんでした。'),
  ch('q2', 'usage', 'Vilket av följande är en energikälla för Karin?', ['Promenader', 'Långa möten', 'Mejl på kvällen', 'Övertid'],
     'Promenader, vänner och hennes gamla hobby, att måla, gav energi.', '{散歩|さんぽ}、{友達|ともだち}、{絵|え}を{描|か}くことがカリンに{元気|げんき}を{与|あた}えます。'),
  tf('q3', 'detail', 'Karin svarar på mejl sent på kvällen.', False,
     'Nu svarar Karin inte på mejl efter klockan sex.', '{今|いま}は{6時|ろくじ}{以降|いこう}はメールに{返信|へんしん}しません。'),
  ch('q4', 'usage', 'Vad gör Karin under sina mikropauser?', ['Hon sträcker på sig och tittar ut', 'Hon läser mejl', 'Hon går hem', 'Hon äter lunch'],
     'Hon tar en mikropaus varje timme, sträcker på sig och tittar ut genom fönstret.', '1{時間|じかん}ごとに{短|みじか}い{休憩|きゅうけい}をとり、{体|からだ}を{伸|の}ばして{窓|まど}の{外|そと}を{見|み}ます。'),
  tf('q5', 'inference', 'Karin mår bättre nu än förra hösten, men inte perfekt.', True,
     '– Jag mår någorlunda bra nu, säger hon, och det är mycket bättre än förra hösten.', '「まあまあ」と{言|い}っているので、{完全|かんぜん}ではありませんが、{前|まえ}よりずっとよくなっています。'),
 ])
conv = ('Ni pratar om vad som ger och tar energi i vardagen.',
 ['Vad är din största energitjuv?', 'Vilka energikällor har du?',
  'Brukar du jobba över? Varför eller varför inte?', 'Hur får man bättre balans mellan arbete och fritid?'])
v2(264, 'balans-mellan-aktivitet-och-aterhamtning', 'Energi i vardagen', '{毎日|まいにち}のエネルギー',
   'Lär dig prata om vad som ger och tar energi, och om hur man hittar en bättre balans mellan jobb och vila.',
   '{元気|げんき}を{与|あた}えるものと{奪|うば}うもの、そして{仕事|しごと}と{休息|きゅうそく}のよいバランスの{見|み}つけ{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['hälsa', 'arbete', 'fritid'])
