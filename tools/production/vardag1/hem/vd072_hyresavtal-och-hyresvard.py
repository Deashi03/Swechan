import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Lena får ett eget kontrakt', [
 'Lena har hyrt en lägenhet i andra hand i två år. Nu har ägaren sålt lägenheten, och köparen vill bo där själv. Lena måste flytta.',
 'Hon har stått i kö länge och får till sist ett förstahandskontrakt. Hyresvärden är ett stort företag som har många hus i stan.',
 'Lena läser hyresavtalet noga. Hyran är nio tusen kronor i månaden. Hon behöver inte betala någon deposition. – Det är vanligt när man hyr i andra hand, men inte här, säger hennes vän Johan.',
 'Ett villkor i kontraktet är att man inte får röka i lägenheten. Det är inget problem för Lena. Hon skriver under och får nycklarna samma dag.',
 'I huset bor många andra hyresgäster. En granne hälsar på henne i trappan. – Välkommen! Här är det lugnt, säger hon. Nu kan jag bo kvar så länge jag vill, tänker Lena glatt.'],
 [ch('q1', 'detail', 'Varför måste Lena flytta?', ['Köparen vill bo i lägenheten själv.', 'Hyran är för hög.', 'Hon har fått ett nytt jobb.', 'Grannarna är inte trevliga.'],
     'Nu har ägaren sålt lägenheten, och köparen vill bo där själv.', '{持|も}ち{主|ぬし}が{部屋|へや}を{売|う}り、{買|か}い{手|て}が{自分|じぶん}で{住|す}みたいからです。'),
  ch('q2', 'usage', 'Lena får ett förstahandskontrakt. Vad betyder det?', ['Hon hyr direkt av hyresvärden.', 'Hon hyr av en annan hyresgäst.', 'Hon köper lägenheten.', 'Hon får bara bo där en månad.'],
     'Hon har stått i kö länge och får till sist ett förstahandskontrakt.', '{大家|おおや}と{直接|ちょくせつ}{賃貸契約|ちんたいけいやく}を{結|むす}ぶということです。'),
  tf('q3', 'detail', 'Lena måste betala en deposition.', False,
     'Hon behöver inte betala någon deposition.', 'レーナは{敷金|しききん}を{払|はら}う{必要|ひつよう}がありません。'),
  ch('q4', 'detail', 'Vad får man inte göra i lägenheten?', ['Röka', 'Ha en hund', 'Spela musik', 'Ha fest'],
     'Ett villkor i kontraktet är att man inte får röka i lägenheten.', '{契約|けいやく}の{条件|じょうけん}で、{部屋|へや}の{中|なか}でたばこを{吸|す}ってはいけません。'),
  tf('q5', 'inference', 'Lena känner sig tryggare nu än när hon hyrde i andra hand.', True,
     'Nu kan jag bo kvar så länge jag vill, tänker Lena glatt.', '{直接|ちょくせつ}の{契約|けいやく}なので、{好|す}きなだけ{住|す}み{続|つづ}けられると{喜|よろこ}んでいます。')])
conv = ('Ni pratar om att hyra en bostad: kontrakt, hyra och hyresvärdar i Sverige och i Japan.',
 ['Hyr du eller äger du din bostad?', 'Vad är viktigt att läsa i ett hyresavtal?',
  'Måste man betala deposition eller nyckelpengar när man hyr i Japan?', 'Hur hittar man en lägenhet där du bor?'])
FS = [{'text': 'Deposition förekommer främst vid andrahandsuthyrning; vid förstahandskontrakt är det ovanligt.', 'source': 'Hyresgästföreningen, hyresgastforeningen.se', 'checked': '2026-11-26', 'recheck': 'årligen'}]
vd(72, 'hyresavtal-och-hyresvard', 'Hyresavtal och hyresvärd', '{賃貸契約|ちんたいけいやく}と{大家|おおや}',
   'Lär dig prata om att hyra en bostad, förstå vad som står i ett hyresavtal och berätta om att få ett eget kontrakt.',
   '{住|す}まいを{借|か}りることについて{話|はな}し、{賃貸借契約|ちんたいしゃくけいやく}に{書|か}いてあることを{理解|りかい}し、{自分|じぶん}の{契約|けいやく}を{得|え}たことを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['bostad', 'hyra'], factSources=FS)
