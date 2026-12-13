import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förskoleplats.1', synonyms=[{'senseId': 's.barnomsorg.1', 'relation': 'related'}], usageNote={
    'sv': 'En förskoleplats är en plats för ett visst barn. Förskolan är själva verksamheten, där barnen är medan föräldrarna arbetar eller studerar.',
    'ja': '「förskoleplats」は、ある{子|こ}どものための{枠|わく}です。「förskola」は、{親|おや}が{働|はたら}いたり{勉強|べんきょう}したりしている{間|あいだ}に{子|こ}どもが{過|す}ごす{保育園|ほいくえん}そのものです。'})
fix('s.mellanstadium.1', explanation={
    'sv': 'Mellanstadiet kommer efter lågstadiet, och efter det kommer de tre sista åren i grundskolan. Eleverna får fler lärare och fler ämnen, och i årskurs 6 får de betyg för första gången.',
    'ja': '{中学年|ちゅうがくねん}は{低学年|ていがくねん}のあとの{段階|だんかい}で、そのあとに{基礎学校|きそがっこう}の{最後|さいご}の3{年間|ねんかん}が{続|つづ}きます。{先生|せんせい}や{教科|きょうか}が{増|ふ}え、6{年生|ねんせい}で{初|はじ}めて{成績|せいせき}がつきます。'})
fix('s.kommunal.1', explanation={
    'sv': 'Kommunal används om allt som kommunen äger, betalar eller ansvarar för: en kommunal skola, kommunala bostäder, en kommunal simhall. Ordet används ibland också om regioner.',
    'ja': '「kommunal」は、{市町村|しちょうそん}が{持|も}っている、{費用|ひよう}を{払|はら}っている、または{責任|せきにん}を{持|も}つものすべてに{使|つか}います。「{市立|しりつ}の{学校|がっこう}」「{公営|こうえい}{住宅|じゅうたく}」「{市営|しえい}プール」などです。{広域|こういき}{自治体|じちたい}も{含|ふく}めて{使|つか}うこともあります。'})
reading = ('Hur den svenska skolan är ordnad', [
 'I Sverige börjar de flesta barn på förskolan när de är ett eller två år gamla. Föräldrarna söker en förskoleplats hos kommunen, och kommunen måste erbjuda en plats inom fyra månader. Förskolan kostar lite, och avgiften beror på föräldrarnas lön.',
 'Det år barnet fyller sex år börjar det i förskoleklass. Förskoleklassen är obligatorisk och ligger oftast i samma skola som de första årskurserna. Barnen leker mycket, men de börjar också lära sig bokstäver och siffror.',
 'Sedan kommer grundskolan, som har nio årskurser och är delad i tre stadier. Lågstadiet är årskurs 1–3. Där har barnen oftast en klasslärare. På mellanstadiet, årskurs 4–6, får eleverna fler lärare och sina första betyg. Högstadiet är årskurs 7–9, och där har eleverna en lärare i varje ämne.',
 'Grundskolan är avgiftsfri. Eleverna betalar inte för böcker eller lunch. De flesta går i en kommunal skola, men många väljer en friskola. En friskola drivs till exempel av ett företag eller en förening, men den får pengar från kommunen för varje elev och får inte ta betalt.',
 'Ett läsår börjar i augusti och slutar i juni. Det är delat i en hösttermin och en vårtermin. Efter vårterminen har eleverna sommarlov i ungefär tio veckor. I Japan börjar skolåret i stället i april.'],
 [ch('q1', 'detail', 'När börjar ett barn i förskoleklass?', ['Det år barnet fyller sex år', 'När barnet är ett år', 'När barnet fyller sju år', 'Efter sommarlovet i årskurs 1'],
     'Det år barnet fyller sex år börjar det i förskoleklass.', '{子|こ}どもは6{歳|さい}になる{年|とし}に{就学前|しゅうがくまえ}クラスに{入|はい}ります。'),
  tf('q2', 'detail', 'Eleverna i grundskolan betalar för sin lunch.', False,
     'Eleverna betalar inte för böcker eller lunch.', '{基礎学校|きそがっこう}の{生徒|せいと}は、{本|ほん}にも{昼食|ちゅうしょく}にもお{金|かね}を{払|はら}いません。'),
  ch('q3', 'usage', 'Vilket ord passar? Årskurs 7–9 kallas …', ['högstadiet', 'lågstadiet', 'mellanstadiet', 'förskoleklassen'],
     'Högstadiet är årskurs 7–9, och där har eleverna en lärare i varje ämne.', '7〜9{年生|ねんせい}は「högstadiet（{高学年|こうがくねん}）」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'En friskola får ta betalt av eleverna om den vill.', False,
     'En friskola drivs till exempel av ett företag eller en förening, men den får pengar från kommunen för varje elev och får inte ta betalt.', '{独立系|どくりつけい}の{学校|がっこう}は{市|し}から{生徒|せいと}{一人|ひとり}ごとにお{金|かね}をもらうので、{生徒|せいと}からお{金|かね}を{取|と}ってはいけません。'),
  ch('q5', 'inference', 'Vad är en skillnad mellan lågstadiet och högstadiet?', ['På lågstadiet har barnen oftast en klasslärare', 'På lågstadiet får barnen betyg', 'Högstadiet kostar pengar', 'Lågstadiet är inte obligatoriskt'],
     'Där har barnen oftast en klasslärare.', '{低学年|ていがくねん}ではたいてい{担任|たんにん}の{先生|せんせい}が{一人|ひとり}ですが、{高学年|こうがくねん}では{教科|きょうか}ごとに{先生|せんせい}がいます。')])
conv = ('Ni pratar om skolan i Sverige och i andra länder.',
 ['Hur gammal var du när du började skolan?', 'Hur långt var sommarlovet där du gick i skolan?',
  'Vad tycker du om att det finns friskolor som drivs av företag?', 'Vilket stadium i skolan tyckte du bäst om? Varför?'])
fo(21, 'forskola-och-grundskola', 'Förskola och grundskola', '{就学前教育|しゅうがくまえきょういく}と{基礎学校|きそがっこう}',
   'Lär dig förklara hur den svenska skolan är ordnad för barn, från förskolan till högstadiet, och vad som är annorlunda än i Japan.',
   '{保育園|ほいくえん}から{基礎学校|きそがっこう}の{高学年|こうがくねん}まで、スウェーデンの{学校|がっこう}のしくみと、{日本|にほん}との{違|ちが}いを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'barndom'],
   factSources=[('Kommunen ska erbjuda förskoleplats inom fyra månader efter ansökan', 'Skollagen (2010:800) 8 kap. 14 §', 'årligen')])
