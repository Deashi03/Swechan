import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.lopp.3', defSv='Den väg som en flod går genom landskapet.', defJa='{川|かわ}が{流|なが}れていく{道筋|みちすじ}。',
    examples=[{'sv': 'Vi följde flodens lopp upp till sjön.', 'ja': 'わたしたちは{川|かわ}の{流|なが}れに{沿|そ}って、{湖|みずうみ}まで{上|のぼ}りました。'}])
fix('s.spurta.1', usageNote={'sv': 'Spurta används om slutet av ett lopp, när man har sprungit länge och tar i allt man kan på slutet.',
    'ja': '「spurta」は、{長|なが}く{走|はし}ったあと、レースの{終|お}わりに{全力|ぜんりょく}を{出|だ}すときに{使|つか}います。'})

reading = ('Aiko springer Göteborgsvarvet', [
 'Knappt ett år efter sin första mil står Aiko i Göteborg med tiotusentals andra löpare. Hon ska springa Göteborgsvarvet, ett halvmaraton och ett av de största motionsloppen i världen.',
 'Dagen före hämtade hon sitt startnummer. Nu väntar hon vid starten. Hon är nervös, men hon tänker inte tävla mot någon. Hon vill bara klara loppet på under två och en halv timme.',
 'Längs banan står musikband och massor av människor som hejar på. Vid varje vätskekontroll delar funktionärer ut vatten och sportdryck. Aiko tar en mugg och dricker medan hon går några steg.',
 'Efter 17 kilometer har hon ont i benen. Då tänker Aiko på ekiden i Japan, där lagen springer stafett och varje löpare kämpar för de andra. Hon orkar vidare och spurtar de sista hundra metrarna.',
 'Aiko går i mål och får en medalj runt halsen. Sluttiden blir två timmar och tjugoen minuter. Det blir automatiskt personligt rekord, eftersom hon aldrig har sprungit ett halvmaraton förut. Erik kramar henne. ”Ett maraton nästa år?” frågar han. Aiko skrattar: ”Eller en triathlon. Eller kanske hela klassikern.”',
 ], [
 ch('q1', 'detail', 'Vad är Göteborgsvarvet?', ['Ett halvmaraton', 'Ett maraton', 'En triathlon', 'En stafett'],
    'Hon ska springa Göteborgsvarvet, ett halvmaraton …', 'ハーフマラソンです。'),
 ch('q2', 'detail', 'Vad gör funktionärerna vid vätskekontrollerna?', ['De delar ut vatten och sportdryck', 'De tar tid på löparna', 'De säljer medaljer', 'De spelar musik'],
    'Vid varje vätskekontroll delar funktionärer ut vatten och sportdryck.', '{水|みず}とスポーツドリンクを{配|くば}ります。'),
 ch('q3', 'usage', 'Vad betyder det att Aiko spurtar på slutet?', ['Hon springer så fort hon kan', 'Hon slutar springa', 'Hon går en bit', 'Hon dricker vatten'],
    'Hon orkar vidare och spurtar de sista hundra metrarna.', '{最後|さいご}にできるだけ{速|はや}く{走|はし}るという{意味|いみ}です。'),
 tf('q4', 'detail', 'Aiko vill vinna loppet.', False,
    '… hon tänker inte tävla mot någon.', '{誰|だれ}かと{競|きそ}うつもりはありません。'),
 tf('q5', 'inference', 'Aiko har aldrig sprungit ett maraton.', True,
    '… eftersom hon aldrig har sprungit ett halvmaraton förut.', 'ハーフマラソンより{長|なが}く{走|はし}ったことがないので、マラソンもまだです。'),
 ])
conv = ('Ni pratar om lopp och tävlingar för motionärer.',
 ['Har du någon gång varit med i ett lopp? Hur kändes det?', 'Skulle du hellre springa ett maraton eller göra en triathlon?', 'Varför tror du att så många vill springa lopp?', 'Har du sett ekiden på tv? Vad är speciellt med den?'])
v3(157, 'uthallighetstavlingar', 'Uthållighetstävlingar', '{持久系|じきゅうけい}の{大会|たいかい}',
   'Du lär dig att prata om lopp och tävlingar för motionärer: hur man förbereder sig, vad som händer från start till mål och vad kända svenska lopp och utmaningar innebär.',
   '{市民|しみん}ランナーなどが{参加|さんか}するレースや{大会|たいかい}について{話|はな}せるようになります。{準備|じゅんび}のしかた、スタートからゴールまでの{流|なが}れ、そしてスウェーデンの{有名|ゆうめい}なレースや{挑戦|ちょうせん}について{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'tävling', 'löpning'])
