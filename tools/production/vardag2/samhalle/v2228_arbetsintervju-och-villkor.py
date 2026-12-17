import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.dygnsvila.1', defSv='Den tid utan arbete som man måste få under 24 timmar, enligt lagen minst elva timmar i följd.')
fix('s.köpkraft.1', examples=[{'sv': 'När priserna går upp snabbare än lönerna minskar köpkraften.', 'ja': '{物価|ぶっか}が{給料|きゅうりょう}より{速|はや}く{上|あ}がると、{購買力|こうばいりょく}が{下|さ}がります。'},
                              {'sv': 'Många äldre har fått sämre köpkraft.', 'ja': '{多|おお}くの{高齢者|こうれいしゃ}の{購買力|こうばいりょく}が{下|さ}がりました。'}])

reading = ('Intervjun', [
 'Två veckor efter att Elin skickade sin ansökan ringer en rekryterare från ett företag i Malmö. Företaget har fått sextio ansökningar, men det ska bara kalla till intervju med fem av dem. Elin är en av dem och får komma på tisdag.',
 'På tisdagen intervjuar chefen och rekryteraren henne i en timme. – Vad är din största svaghet? frågar chefen. – Jag vill gärna göra allt själv, men jag har lärt mig att be om hjälp, svarar Elin.',
 'Sedan berättar chefen om arbetstiderna. Alla stämplar in med en app när de kommer. – Ibland behöver vi arbeta övertid, säger han. Men vi ser alltid till att alla får sin dygnsvila.',
 'Till sist pratar de om lön. Elin har bott i Japan i många år, och hon vet att prisnivån i Sverige är högre. – Jag vill ha en lön som ger mig bra köpkraft här, säger hon. Chefen lovar att tänka på det.',
 'Det var den sista intervjun i rekryteringen. Nu gör företaget en referenstagning och ringer hennes förra chef i Japan. En vecka senare får Elin ett erbjudande. Företaget vill anställa henne från första maj!',
 ], [
  ch('q1', 'detail', 'Hur många sökande kallar företaget till intervju?', ['Fem', 'Sextio', 'Två', 'En'],
     'Företaget har fått sextio ansökningar, men det ska bara kalla till intervju med fem av dem.', '{会社|かいしゃ}は60{件|けん}の{応募|おうぼ}のうち、5{人|にん}だけを{面接|めんせつ}に{呼|よ}びます。'),
  ch('q2', 'detail', 'Vad säger Elin är hennes största svaghet?', ['Hon vill gärna göra allt själv.', 'Hon är inte noggrann.', 'Hon tycker inte om siffror.', 'Hon kommer ofta för sent.'],
     '– Jag vill gärna göra allt själv, men jag har lärt mig att be om hjälp, svarar Elin.', 'エリンは、{何|なん}でも{自分|じぶん}でやりたがるのが{短所|たんしょ}だと{答|こた}えます。'),
  ch('q3', 'usage', 'Vad gör de anställda när de stämplar in?', ['De visar i en app att de har börjat arbeta.', 'De går hem för dagen.', 'De skriver under ett avtal.', 'De betalar för lunchen.'],
     'Alla stämplar in med en app när de kommer.', '{社員|しゃいん}は{来|き}たときにアプリで{出勤|しゅっきん}を{記録|きろく}します。'),
  tf('q4', 'inference', 'Elin tror att samma lön räcker till mindre i Sverige än i Japan.', True,
     'Elin har bott i Japan i många år, och hon vet att prisnivån i Sverige är högre.', 'スウェーデンの{物価|ぶっか}のほうが{高|たか}いので、{同|おな}じ{給料|きゅうりょう}でも{買|か}えるものが{少|すく}なくなります。'),
  tf('q5', 'detail', 'Företaget ringer Elins förra chef i Japan.', True,
     'Nu gör företaget en referenstagning och ringer hennes förra chef i Japan.', '{会社|かいしゃ}はリファレンスチェックのために、{日本|にほん}での{前|まえ}の{上司|じょうし}に{電話|でんわ}します。'),
 ])
conv = ('Ni pratar om arbetsintervjuer och om vad man frågar om villkoren på ett nytt jobb.',
 ['Vad brukar man fråga om på en arbetsintervju i Japan?', 'Vad svarar du om någon frågar efter din största svaghet?',
  'Är det vanligt att arbeta övertid där du har jobbat?', 'Vad är viktigast för dig på ett nytt jobb: lön, arbetstider eller något annat?'])
v2(228, 'arbetsintervju-och-villkor', 'Arbetsintervju och villkor', '{採用面接|さいようめんせつ}と{労働条件|ろうどうじょうけん}',
   'Lär dig förstå hur en rekrytering går till och prata om arbetstider och lön på en arbetsintervju.',
   '{採用|さいよう}の{流|なが}れを{理解|りかい}し、{面接|めんせつ}で{勤務時間|きんむじかん}や{給料|きゅうりょう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['arbete', 'jobbsökande'],
   factSources=[('Det är vanligt att arbetsgivaren tar referenser på de sökande som är kvar i slutet av rekryteringen.', 'Arbetsförmedlingen, arbetsformedlingen.se: ”Förbered dig inför intervjun”', 'årligen'),
                ('Prisnivån i Sverige är högre än i Japan.', 'Eurostat/OECD, jämförande prisnivåer (PPP)', 'årligen')])
