import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Takeshi flyger till Kiruna', [
 'Takeshi ska flyga från Stockholm till Kiruna för att se norrsken. Han kommer till flygplatsen två timmar före avgång, för han vill inte stressa.',
 'Han ska lämna en stor väska, så han går först till självincheckningen. Men maskinen säger bara att något är fel. Han går i stället till incheckningsdisken. – Du har redan checkat in i appen, säger kvinnan bakom disken. Du behöver bara lämna väskan på bagageinlämningen där borta.',
 'Hon skriver ut ett boardingkort åt honom. Där står hans plats och vilken gate han ska till. – Boardingen börjar fyrtio minuter före avgång, säger hon. Incheckningen stänger en timme före avgång, så du har gott om tid.',
 'Sedan går Takeshi till säkerhetskontrollen. Det är lång kö. När det blir hans tur lägger han jackan och datorn i en låda. Säkerhetspersonalen ber honom gå igenom en gång till, för han har glömt sin mobil i fickan.',
 'Till sist sitter han vid gaten. Det är många passagerare som ska till Kiruna i kväll. – Alla passagerare till Kiruna är välkomna till gate 12, säger en röst. Takeshi tar sin väska och ler. Snart ser han norrskenet.'],
 [ch('q1', 'detail', 'Varför går Takeshi till incheckningsdisken?', ['Maskinen säger att något är fel.', 'Han har ingen väska.', 'Han vill byta plats.', 'Han har glömt sin biljett.'],
     'Men maskinen säger bara att något är fel.', '{自動|じどう}チェックイン{機|き}が「エラー」と{表示|ひょうじ}するだけだからです。'),
  tf('q2', 'detail', 'Takeshi har redan checkat in i appen.', True,
     '– Du har redan checkat in i appen, säger kvinnan bakom disken.', 'タケシはすでにアプリでチェックインしていました。'),
  ch('q3', 'usage', 'Vad står det på boardingkortet?', ['Hans plats och vilken gate han ska till', 'Hur mycket väskan väger', 'När han ska åka hem', 'Var han ska bo i Kiruna'],
     'Där står hans plats och vilken gate han ska till.', '{搭乗券|とうじょうけん}には{座席|ざせき}と{行|い}くゲートが{書|か}いてあります。'),
  ch('q4', 'inference', 'Varför ber säkerhetspersonalen Takeshi gå igenom igen?', ['Han har mobilen kvar i fickan.', 'Han har ingen biljett.', 'Han har glömt sin jacka.', 'Han är för sen.'],
     'Säkerhetspersonalen ber honom gå igenom en gång till, för han har glömt sin mobil i fickan.', 'ポケットに{携帯|けいたい}を{入|い}れたままだったので、もう{一度|いちど}{通|とお}るように{言|い}われました。'),
  tf('q5', 'inference', 'Takeshi ser fram emot resan.', True,
     'Takeshi tar sin väska och ler.', 'タケシは{笑顔|えがお}で、もうすぐオーロラが{見|み}られるのを{楽|たの}しみにしています。')])
conv = ('Ni pratar om att flyga och om flygplatser.',
 ['Hur checkar du helst in: i appen, i en maskin eller vid disken?', 'Hur tidigt brukar du vara på flygplatsen?', 'Har du varit med om något i säkerhetskontrollen?', 'Vart skulle du vilja flyga i Sverige eller i Japan?'])
v3(178, 'incheckning-och-sakerhetskontroll', 'Incheckning och säkerhetskontroll', 'チェックインと{保安検査|ほあんけんさ}',
   'Lär dig checka in och lämna bagage på flygplatsen, förstå vad personalen säger i säkerhetskontrollen och hitta rätt gate.',
   '{空港|くうこう}でチェックインして{荷物|にもつ}を{預|あず}け、{保安検査|ほあんけんさ}で{係員|かかりいん}の{言|い}うことを{理解|りかい}して、{正|ただ}しいゲートを{見|み}つけられるようになります。',
   'A2', reading, conv, tags=['vardag', 'resor', 'flyg'])
