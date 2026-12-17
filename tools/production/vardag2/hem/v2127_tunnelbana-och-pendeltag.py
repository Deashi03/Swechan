import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.trängas.1', examples=[{'sv': 'Vi trängdes på tåget i morse.', 'ja': '{今朝|けさ}の{電車|でんしゃ}はぎゅうぎゅう{詰|づ}めでした。'}])

reading = ('Till jobbet och ut i skärgården', [
 'Johan bor i en förort söder om Stockholm och jobbar i innerstaden. Varje morgon tar han pendeltåget in till stan och byter sedan till tunnelbanan.',
 'Klockan halv åtta är det mycket folk. På pendeltåget får han nästan aldrig sitta, och alla trängs vid dörrarna.',
 'På stationen i stan går han mot nedgången till tunnelbanan. Han blippar sitt kort vid spärren och tar rulltrappan ner. Den är lång, och här ska man stå till höger, så att de som har bråttom kan gå förbi till vänster.',
 'En gång stod en turist till vänster och tittade på sin karta. – Ursäkta, sa en man bakom honom. Turisten förstod direkt och flyttade sig.',
 'På helgerna är det lugnare. En lördag i juni tar Johan och hans flickvän Sofia tunnelbanan till stan och sedan en båt ut i skärgården.',
 'Efter en timme får de gå i land på en liten ö. Där finns inga bilar, ingen tunnelbana och inga människor som trängs. – Här kunde jag bo, säger Johan.',
 ], [
  ch('q1', 'detail', 'Hur kommer Johan in till stan på morgonen?', ['Med pendeltåg', 'Med båt', 'Med bil', 'Med cykel'],
     'Varje morgon tar han pendeltåget in till stan och byter sedan till tunnelbanan.', '{毎朝|まいあさ}、{通勤|つうきん}{電車|でんしゃ}で{町|まち}へ{行|い}き、{地下鉄|ちかてつ}に{乗|の}り{換|か}えます。'),
  tf('q2', 'detail', 'Johan får alltid sitta på pendeltåget.', False,
     'På pendeltåget får han nästan aldrig sitta, och alla trängs vid dörrarna.', '{通勤|つうきん}{電車|でんしゃ}ではほとんど{座|すわ}れません。'),
  ch('q3', 'usage', 'Varför står Johan till höger i rulltrappan?', ['Så att de som har bråttom kan gå förbi', 'För att han är trött', 'För att han ska gå av till höger', 'För att det är förbjudet att gå'],
     'Den är lång, och här ska man stå till höger, så att de som har bråttom kan gå förbi till vänster.', '{急|いそ}いでいる{人|ひと}が{左側|ひだりがわ}を{通|とお}れるように、{右側|みぎがわ}に{立|た}ちます。'),
  ch('q4', 'detail', 'Var blippar Johan sitt kort?', ['Vid spärren', 'I rulltrappan', 'På pendeltåget', 'På båten'],
     'Han blippar sitt kort vid spärren och tar rulltrappan ner.', '{改札|かいさつ}でカードをかざします。'),
  tf('q5', 'inference', 'Johan tycker om att det är lugnt på ön.', True,
     '– Här kunde jag bo, säger Johan.', '{車|くるま}も{人|ひと}ごみもない{島|しま}が{気|き}に{入|い}って、「ここに{住|す}みたい」と{言|い}っています。'),
 ])
conv = ('Ni pratar om att åka till jobbet eller skolan med tåg och tunnelbana.',
 ['Hur åker du till jobbet eller skolan?', 'Står man till höger eller till vänster i rulltrappan i Japan?', 'Hur känns det att trängas på ett fullt tåg?', 'Har du varit i skärgården? Vad gjorde du där?'])
v2(127, 'tunnelbana-och-pendeltag', 'Tunnelbana och pendeltåg', '{地下鉄|ちかてつ}と{通勤|つうきん}{電車|でんしゃ}',
   'Lär dig prata om att pendla med tåg och tunnelbana, hitta rätt på stationen och förstå de oskrivna reglerna i rulltrappan.',
   '{電車|でんしゃ}や{地下鉄|ちかてつ}での{通勤|つうきん}について{話|はな}し、{駅|えき}で{迷|まよ}わずに{移動|いどう}して、エスカレーターでの{暗黙|あんもく}のきまりを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['resor', 'kollektivtrafik', 'stad'])
