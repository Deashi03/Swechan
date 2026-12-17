import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.obligation.1', explanation={
    'sv': 'En obligation är ett lån som man ger till en stat, en kommun eller ett företag. Den som köper obligationen lånar alltså ut pengar och får ränta, ofta en gång om året. När tiden är slut får man tillbaka hela summan. Man kan också sälja obligationen till någon annan innan dess.',
    'ja': '「obligation」は、{国|くに}、{自治体|じちたい}、{会社|かいしゃ}などにお{金|かね}を{貸|か}すことです。{債券|さいけん}を{買|か}った{人|ひと}はお{金|かね}を{貸|か}すことになり、ふつう{年|ねん}に{一度|いちど}{利息|りそく}を{受|う}け{取|と}ります。{期間|きかん}が{終|お}わると、{元|もと}の{金額|きんがく}が{全部|ぜんぶ}{返|かえ}ってきます。それより{前|まえ}に、{他|た}の{人|ひと}に{売|う}ることもできます。'})
reading = ('Att låna ut pengar till staten', [
 'Det finns många sätt att placera pengar. Det vanligaste är ett sparkonto. Pengarna på kontot skyddas av insättningsgarantin: om banken går i konkurs betalar staten tillbaka pengarna, upp till en viss gräns. Men räntan på ett sparkonto är ofta låg.',
 'Ett annat sätt är att köpa obligationer. En obligation är ett lån. När man köper en obligation lånar man ut pengar till en stat, en kommun eller ett företag, och man får ränta för det. Pengarna från räntan kallas ränteintäkter.',
 'Varje obligation har en löptid, till exempel fem eller tio år. När löptiden är slut förfaller obligationen, och då får man tillbaka hela summan. Man kan också sälja obligationen till någon annan innan dess.',
 'Staten lånar upp pengar genom att ge ut statsobligationer när den behöver mer pengar än den får in i skatt. Statsobligationer räknas som mycket säkra, eftersom staten nästan alltid kan betala tillbaka. Därför är räntan ofta låg.',
 'En företagsobligation ger oftast högre ränta. Det beror på att det är större risk att ett företag inte kan betala tillbaka. Den som väljer en placering måste alltså tänka på både ränta och risk: hög ränta betyder ofta hög risk.'],
 [tf('q1', 'detail', 'Insättningsgarantin skyddar pengarna på ett sparkonto om banken går i konkurs.', True,
     'Pengarna på kontot skyddas av insättningsgarantin: om banken går i konkurs betalar staten tillbaka pengarna, upp till en viss gräns.', '{銀行|ぎんこう}が{破産|はさん}しても、{預金保険|よきんほけん}によって{一定|いってい}の{額|がく}まで{国|くに}がお{金|かね}を{返|かえ}します。'),
  ch('q2', 'usage', 'Vilket ord passar? Obligationen … om tre år, och då får du tillbaka pengarna.', ['förfaller', 'placerar', 'lånar upp', 'köper'],
     'När löptiden är slut förfaller obligationen, och då får man tillbaka hela summan.', '{期間|きかん}が{終|お}わって{満期|まんき}になることを「förfalla」と{言|い}います。'),
  ch('q3', 'detail', 'Vad är en obligation, enligt texten?', ['Ett lån', 'En del av ett företag', 'Ett sparkonto', 'En skatt'],
     'En obligation är ett lån.', '{債券|さいけん}とは、お{金|かね}を{貸|か}すことです。'),
  ch('q4', 'inference', 'Varför ger företagsobligationer oftast högre ränta än statsobligationer?', ['Det är större risk att företaget inte kan betala tillbaka', 'Företag har mer pengar än staten', 'Företagsobligationer har ingen löptid', 'Staten betalar ingen ränta'],
     'Det beror på att det är större risk att ett företag inte kan betala tillbaka.', '{会社|かいしゃ}がお{金|かね}を{返|かえ}せなくなるリスクが{国|くに}より{大|おお}きいからです。'),
  tf('q5', 'inference', 'En placering med hög ränta har ofta låg risk.', False,
     'Den som väljer en placering måste alltså tänka på både ränta och risk: hög ränta betyder ofta hög risk.', '{金利|きんり}が{高|たか}いと、リスクも{高|たか}いことが{多|おお}いです。')])
conv = ('Ni pratar om olika sätt att spara och placera pengar.',
 ['Var placerar du helst dina pengar, och varför?', 'Vad är viktigast för dig: hög ränta eller låg risk?',
  'Varför tror du att staten lånar pengar genom att ge ut obligationer?', 'Hur sparar man oftast pengar i Japan?'])
fd(79, 'rantor-och-obligationer', 'Räntor och obligationer', '{金利|きんり}と{債券|さいけん}',
   'Lär dig förklara hur en obligation fungerar, varför stater och företag lånar upp pengar och hur ränta och risk hänger ihop.',
   '{債券|さいけん}のしくみ、{国|くに}や{会社|かいしゃ}がお{金|かね}を{借|か}り{入|い}れる{理由|りゆう}、そして{金利|きんり}とリスクの{関係|かんけい}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'bank'])
