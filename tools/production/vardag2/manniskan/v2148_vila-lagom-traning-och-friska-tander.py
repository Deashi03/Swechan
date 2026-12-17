import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.överträning.1', examples=[{'sv': 'Överträning kan ge skador.', 'ja': 'オーバートレーニングはけがの{原因|げんいん}になります。'},
 {'sv': 'Hon var trött hela tiden och trodde att det var överträning.', 'ja': '{彼女|かのじょ}はいつも{疲|つか}れていて、オーバートレーニングだと{思|おも}いました。'}])
fix('s.utmattning.2', examples=[{'sv': 'Axeln gick av på grund av utmattning.', 'ja': '{金属疲労|きんぞくひろう}のために{軸|じく}が{折|お}れました。'},
 {'sv': 'Flygplanets vingar kontrolleras ofta för att se om de har skador av utmattning.', 'ja': '{飛行機|ひこうき}の{翼|つばさ}は、{金属疲労|きんぞくひろう}による{傷|きず}がないか、よく{点検|てんけん}されます。'}])

reading = ('Ett lugnare liv', [
 'Jonas jobbar på ett stort kontor. I jobbannonsen stod det att de sökte någon som var stresstålig. Men förra året var en kollega hemma i flera månader för utmattning, och Jonas började tänka på sin egen hälsa.',
 'Han bestämde sig för att göra bättre hälsoval. Han började springa och gå på gym, men han tränade varje dag. Efter en månad var han trött hela tiden och hade ont i benen.',
 '– Det låter som överträning, sa hans vän Kenji, som är tränare. Kroppen måste få vila. Ha minst en vilodag mellan de hårda passen, och träna på en måttlig nivå i början.',
 'Nu springer Jonas tre gånger i veckan. Efter varje runda sätter han sig på en bänk i parken och pustar ut en stund innan han går hem.',
 'I våras var han också hos tandläkaren. Tandhälsan var bra, men hon visade honom att det fanns lite tandsten i mellanrummen mellan tänderna. – Använd tandtråd varje kväll, sa hon. God munhälsa är viktig för hela kroppen.'],
 [ch('q1', 'detail', 'Varför började Jonas tänka på sin hälsa?', ['En kollega var hemma för utmattning', 'Han blev sjuk', 'Hans läkare sa det', 'Han fick ett nytt jobb'],
     'Men förra året var en kollega hemma i flera månader för utmattning, och Jonas började tänka på sin egen hälsa.', '{同僚|どうりょう}が{極度|きょくど}の{疲労|ひろう}で{何|なん}か{月|げつ}も{仕事|しごと}を{休|やす}んだので、{自分|じぶん}の{健康|けんこう}について{考|かんが}えるようになりました。'),
  tf('q2', 'inference', 'Jonas tränade för mycket i början.', True,
     'Han började springa och gå på gym, men han tränade varje dag.', '{毎日|まいにち}トレーニングをしたので、{体|からだ}が{休|やす}む{時間|じかん}がありませんでした。'),
  ch('q3', 'usage', 'Vad gör Jonas när han pustar ut?', ['Han sitter och vilar en stund', 'Han springer en runda till', 'Han äter middag', 'Han ringer Kenji'],
     'Efter varje runda sätter han sig på en bänk i parken och pustar ut en stund innan han går hem.', '「pusta ut」は、{走|はし}ったあとに{座|すわ}ってしばらくひと{息|いき}つくことです。'),
  ch('q4', 'usage', 'Vad menar Kenji med en måttlig nivå?', ['Inte för hårt och inte för lätt', 'Så hårt som möjligt', 'Bara korta promenader', 'Ingen träning alls'],
     'Ha minst en vilodag mellan de hårda passen, och träna på en måttlig nivå i början.', '「måttlig」は、{強|つよ}すぎず{弱|よわ}すぎない、ほどほどという{意味|いみ}です。'),
  tf('q5', 'detail', 'Tandläkaren sa att Jonas hade dålig tandhälsa.', False,
     'Tandhälsan var bra, men hon visade honom att det fanns lite tandsten i mellanrummen mellan tänderna.', '{歯|は}の{健康|けんこう}は{良|よ}かったのですが、{歯|は}と{歯|は}の{間|あいだ}に{少|すこ}し{歯石|しせき}がありました。'),
 ])
conv = ('Ni pratar om vila, träning och vanor som är bra för hälsan.',
 ['Hur många dagar i veckan tränar du? Har du vilodagar?', 'Vilket hälsoval är lätt för dig, och vilket är svårt?',
  'Hur ofta går man till tandläkaren i Japan?', 'Vad gör du för att pusta ut efter en stressig vecka?'])
v2(148, 'vila-lagom-traning-och-friska-tander', 'Vila, lagom träning och friska tänder', '{休養|きゅうよう}、ほどほどの{運動|うんどう}、{健康|けんこう}な{歯|は}',
   'Lär dig prata om hur man tar hand om sin hälsa: att vila mellan träningspassen, inte träna för hårt och sköta tänderna.',
   'トレーニングの{合間|あいま}に{休|やす}むこと、やりすぎないこと、{歯|は}の{手入|てい}れなど、{健康|けんこう}に{気|き}をつける{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'träning', 'tänder'])
