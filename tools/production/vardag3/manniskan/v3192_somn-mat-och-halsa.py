import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.läkningstid.1', examples=[{'sv': 'Om man har gjort sig illa i armen kan läkningstiden vara flera veckor.', 'ja': '{腕|うで}をけがすると、{治|なお}るまでに{数週間|すうしゅうかん}かかることがあります。'}])
fix('s.chock.2', examples=[{'sv': 'Patienten var i chock och fick blod.', 'ja': '{患者|かんじゃ}はショック{状態|じょうたい}で、{輸血|ゆけつ}を{受|う}けました。'}])
reading = ('Annas sommar', [
 'I juni föll Anna av cykeln på väg hem från jobbet. Hon var i chock och kunde inte stå. På sjukhuset såg läkaren att benet var av. De första veckorna fick hon sitta i rullstol. – Läkningstiden är ungefär två månader, sa läkaren.',
 'Att vara hemma hela dagen var tråkigt. Anna tittade på mobilen till sent på natten och sov dåligt. I juli är det ljust nästan hela natten, och solen kom in i sovrummet tidigt på morgonen.',
 'I augusti var hon på vårdcentralen. Sjuksköterskan mätte blodtrycket och frågade hur hon mådde. – Jag är trött hela tiden, sa Anna. – Din sömnkvalitet är nog dålig, svarade sjuksköterskan. Köp en mörkläggningsgardin, och ha en skärmfri timme innan du ska sova.',
 'Sjuksköterskan pratade också om mat. Anna åt mycket godis och drack läsk. – Titta på sockerhalten på förpackningen, sa hon. Välj gärna mat som är nyckelhålsmärkt. Och tänk på ditt vätskeintag: drick vatten i stället för läsk.',
 'Nu kan Anna gå igen. Hon har köpt en mörkläggningsgardin och lägger mobilen i köket på kvällen. Hon sover mycket bättre.',
 ], [
  ch('q1', 'detail', 'Hur länge är läkningstiden för Annas ben?', ['Ungefär två månader', 'En vecka', 'Ett halvår', 'Ett år'],
     '– Läkningstiden är ungefär två månader, sa läkaren.', '{約|やく}2か{月|げつ}です。'),
  ch('q2', 'usage', 'Varför ska Anna köpa en mörkläggningsgardin?', ['Det är ljust nästan hela natten på sommaren.', 'Hennes rum är för kallt.', 'Grannarna kan se in.', 'Hennes gamla gardin är trasig.'],
     'I juli är det ljust nästan hela natten, och solen kom in i sovrummet tidigt på morgonen.', 'スウェーデンの{夏|なつ}は{夜|よる}もほとんど{明|あか}るいので、{光|ひかり}を{通|とお}さないカーテンが{役|やく}に{立|た}ちます。'),
  tf('q3', 'detail', 'Sjuksköterskan mätte blodtrycket på vårdcentralen.', True,
     'Sjuksköterskan mätte blodtrycket och frågade hur hon mådde.', '{看護師|かんごし}が{血圧|けつあつ}を{測|はか}りました。'),
  tf('q4', 'detail', 'Sjuksköterskan säger att Anna ska dricka mer läsk.', False,
     'Och tänk på ditt vätskeintag: drick vatten i stället för läsk.', 'ジュースではなく{水|みず}を{飲|の}むように{言|い}われました。'),
  ch('q5', 'inference', 'Varför sover Anna bättre nu?', ['Hon har ändrat sina vanor på kvällen.', 'Hon tar sömnmedicin.', 'Hon har flyttat.', 'Hon jobbar mer.'],
     'Hon har köpt en mörkläggningsgardin och lägger mobilen i köket på kvällen.', '{遮光|しゃこう}カーテンを{買|か}い、{夜|よる}は{携帯|けいたい}を{台所|だいどころ}に{置|お}くようにしたからです。'),
 ])
conv = ('Ni pratar om sömn, mat och att ta hand om sin hälsa.',
 ['Hur sover du på sommaren och på vintern?', 'Har du en skärmfri stund innan du ska sova?', 'Tittar du på sockerhalten när du handlar?', 'Finns det en symbol som Nyckelhålet i Japan?'])
v3(192, 'somn-mat-och-halsa', 'Sömn, mat och hälsa', '{睡眠|すいみん}、{食事|しょくじ}、{健康|けんこう}',
   'Lär dig prata om hur du sover och äter, förstå råd från vården om bättre vanor och berätta om en skada och hur lång tid den tar att läka.',
   '{睡眠|すいみん}や{食事|しょくじ}について{話|はな}し、よりよい{習慣|しゅうかん}についての{医療機関|いりょうきかん}の{助言|じょげん}を{理解|りかい}し、けがと{治|なお}るまでの{期間|きかん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'sömn', 'mat'])
