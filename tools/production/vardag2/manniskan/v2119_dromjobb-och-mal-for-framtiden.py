import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.drömjobb.1', examples=[{'sv': 'Att bli läkare är hans drömjobb.', 'ja': '{医者|いしゃ}になることが{彼|かれ}の{夢|ゆめ}の{仕事|しごと}です。'}])
fix('s.långsiktig.1', usageNote={'sv': 'Motsatsen är att bara tänka på nuet. Man säger ofta att man tänker långsiktigt.',
    'ja': '{反対|はんたい}は、{今|いま}のことだけを{考|かんが}えることです。「tänka långsiktigt」（{長期的|ちょうきてき}に{考|かんが}える）とよく{言|い}います。'},
    synonyms=[{'senseId': 's.kortsiktig.1', 'relation': 'near'}])

reading = ('Elsas plan', [
 'Elsa är tjugofem år och arbetar i en affär. Hennes drömjobb är att bli lärare. Hon är ambitiös och vill gärna börja plugga igen.',
 'I januari bestämmer hon sig för att sätta upp mål för året. Hon vill läsa klart två kurser på kvällarna och spara pengar varje månad. Hennes målsättning är att börja på lärarutbildningen om två år.',
 'Hennes chef Per tycker att hon är målmedveten. – Du har stora ambitioner, säger han. Det gläder mig att du vill utvecklas, även om jag kommer att sakna dig i affären.',
 'Det är inte alltid lätt. Ibland är Elsa trött efter jobbet och vill hellre träffa vänner. Men hon tänker på sin långsiktiga plan. Varje vecka skriver hon ner vad hon har gjort.',
 'Efter ett halvår ser hon att hon har gjort stora framsteg. Hon har klarat den första kursen och sparat mer än hon trodde. Den kvällen är hon på gott humör och bjuder sin mamma på middag.',
 ], [
  ch('q1', 'detail', 'Vad är Elsas drömjobb?', ['Att bli lärare', 'Att bli chef i affären', 'Att bli läkare', 'Att bli kock'],
     'Hennes drömjobb är att bli lärare.', 'エルサの{夢|ゆめ}の{仕事|しごと}は{教師|きょうし}になることです。'),
  ch('q2', 'detail', 'Vilka mål sätter Elsa upp för året?', ['Läsa två kurser och spara pengar', 'Flytta och byta jobb', 'Resa till Japan', 'Börja träna'],
     'Hon vill läsa klart två kurser på kvällarna och spara pengar varje månad.', 'エルサは{夜|よる}に2つのコースを{終|お}え、{毎月|まいつき}お{金|かね}を{貯|た}めたいと{思|おも}っています。'),
  tf('q3', 'inference', 'Per är glad över Elsas planer, fast han kommer att sakna henne.', True,
     'Det gläder mig att du vill utvecklas, även om jag kommer att sakna dig i affären.', 'ペールは、エルサがいなくなるのはさびしいけれど、{成長|せいちょう}したいと{思|おも}っていることを{喜|よろこ}んでいます。'),
  ch('q4', 'usage', 'Vad betyder det att Elsa tänker på sin ”långsiktiga” plan?', ['Hon tänker på vad hon vill om flera år.', 'Hon tänker bara på i dag.', 'Hon vill ha en kort semester.', 'Hon har ingen plan.'],
     'Men hon tänker på sin långsiktiga plan.', 'エルサは、{何年|なんねん}も{先|さき}を{見|み}た{長期的|ちょうきてき}な{計画|けいかく}のことを{考|かんが}えています。'),
  tf('q5', 'detail', 'Efter ett halvår har Elsa inte klarat någon kurs.', False,
     'Hon har klarat den första kursen och sparat mer än hon trodde.', 'エルサは{最初|さいしょ}のコースに{合格|ごうかく}しました。'),
 ])
conv = ('Ni pratar om mål och drömmar för framtiden.',
 ['Vad är ditt drömjobb?', 'Brukar du sätta upp mål för året? Vilka?', 'Hur märker du att du gör framsteg?', 'Är det bra eller dåligt att vara mycket ambitiös?'])
v2(119, 'dromjobb-och-mal-for-framtiden', 'Drömjobb och mål för framtiden', '{夢|ゆめ}の{仕事|しごと}と{将来|しょうらい}の{目標|もくひょう}',
   'Lär dig berätta om dina drömmar och mål för framtiden och hur du arbetar steg för steg för att nå dem.',
   '{将来|しょうらい}の{夢|ゆめ}や{目標|もくひょう}、そしてそれを{実現|じつげん}するために{少|すこ}しずつどう{努力|どりょく}しているかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'framtid', 'arbete'])
