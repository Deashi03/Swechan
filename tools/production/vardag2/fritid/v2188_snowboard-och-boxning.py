import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.offpist.1', explanation={'sv': 'Den som åker offpist åker i snö som ingen har åkt i, ofta i lössnö, långt från maskinerna och liftpersonalen. Där kan det gå laviner, och ingen kontrollerar snön. Därför ska man ha med sig en apparat som sänder signaler, en spade och en lång stav att söka med, och kolla lavinprognosen innan man åker. I pisten, däremot, har maskiner gjort i ordning snön, och personalen har kontrollerat den.',
    'ja': '「offpist（コース{外|がい}で）」{滑|すべ}る{人|ひと}は、{機械|きかい}やリフトの{係員|かかりいん}から{遠|とお}く{離|はな}れた、{誰|だれ}も{滑|すべ}っていない{雪|ゆき}の{中|なか}を{滑|すべ}ります。そこでは{雪崩|なだれ}が{起|お}きることがあり、{雪|ゆき}を{点検|てんけん}する{人|ひと}もいません。そのため、{信号|しんごう}を{出|だ}す{機械|きかい}（ビーコン）、スコップ、{探|さが}すための{長|なが}い{棒|ぼう}を{持|も}ち、{滑|すべ}る{前|まえ}に{雪崩|なだれ}{予報|よほう}を{確認|かくにん}しなければなりません。それに{対|たい}して、コース（pist）の{雪|ゆき}は{整備|せいび}され、{点検|てんけん}されています。'})
fix('s.uppercut.1', defSv='Ett slag som går underifrån och upp mot motståndarens ansikte.',
    defJa='{下|した}から{上|うえ}へ、{相手|あいて}の{顔|かお}に{向|む}かって{打|う}つパンチ。')

reading = ('Yuki lär Sara åka snowboard', [
 'Yuki kommer från Sapporo och har åkt snowboard sedan hon var tio år. Hennes kollega Sara har bara åkt skidor. En helg i februari åker de till Åre, och Yuki lovar att lära Sara åka snowboard.',
 'Sara hyr en bräda och skor. Yuki visar hur man spänner bindningarna och hur man står på brädan. Sedan åker de släplift, och Sara faller två gånger innan hon kommer upp. Hela förmiddagen ramlar hon i den gröna pisten. – Det är därför jag har ryggskydd, skrattar hon.',
 'På eftermiddagen klarar Sara att svänga flera gånger i rad. Yuki carvar förbi henne och vinkar. I parken ser de några ungdomar åka i en halfpipe. – I Japan är halfpipe stort, säger Yuki.',
 'Yuki berättar om den lätta snön på Hokkaido. Där åker många offpist, men det kan gå laviner. – Då måste man ha lavinsändare och spade, säger hon. Sara bestämmer sig för att stanna i pisten ett tag till.',
 'På kvällen går de till hotellets gym. Sara tränar boxning hemma i Stockholm, och nu är det hennes tur att vara lärare. Hon visar hur man slår en krok från sidan och en uppercut underifrån. – Det här är lättare än snowboard! säger Yuki.',
 ], [
  ch('q1', 'detail', 'Vad visar Yuki först?', ['Hur man spänner bindningarna', 'Hur man carvar', 'Hur man åker i halfpipe', 'Hur man slår en krok'],
     'Yuki visar hur man spänner bindningarna och hur man står på brädan.', 'まずビンディングの{締|し}め{方|かた}と、{板|いた}の{上|うえ}での{立|た}ち{方|かた}を{見|み}せます。'),
  ch('q2', 'detail', 'Varför har Sara ryggskydd?', ['Hon ramlar ofta.', 'Det är kallt.', 'Det är en regel i liften.', 'Hon ska åka offpist.'],
     '– Det är därför jag har ryggskydd, skrattar hon.', '{何度|なんど}も{転|ころ}ぶので、バックプロテクターをつけています。'),
  tf('q3', 'usage', 'Man behöver en lavinsändare när man åker offpist.', True,
     '– Då måste man ha lavinsändare och spade, säger hon.', 'コース{外|がい}を{滑|すべ}るなら、{雪崩|なだれ}ビーコンとスコップが{必要|ひつよう}です。'),
  ch('q4', 'usage', 'Hur går en uppercut?', ['Underifrån och upp', 'Från sidan', 'Rakt fram', 'Uppifrån och ner'],
     'Hon visar hur man slår en krok från sidan och en uppercut underifrån.', 'アッパーカットは{下|した}から{上|うえ}に{打|う}つパンチです。'),
  tf('q5', 'inference', 'Sara vill åka offpist redan nästa dag.', False,
     'Sara bestämmer sig för att stanna i pisten ett tag till.', 'サラはしばらくコースの{中|なか}を{滑|すべ}ることにしました。'),
 ])
conv = ('Ni pratar om snowboard, boxning och om att lära någon en ny sport.',
 ['Har du åkt snowboard? Var det svårt i början?', 'Ska alla ha hjälm och ryggskydd i backen? Varför?', 'Skulle du vilja åka offpist? Vad behöver man tänka på?', 'Har du lärt någon en sport? Hur gick det?'])
v2(188, 'snowboard-och-boxning', 'Snowboard och boxning', 'スノーボードとボクシング',
   'Lär dig berätta hur man börjar åka snowboard och åker säkert, och hur man förklarar några slag i boxning.',
   'スノーボードの{始|はじ}め{方|かた}と{安全|あんぜん}な{滑|すべ}り{方|かた}、そしてボクシングのパンチの{打|う}ち{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'vintersport'],
   factSources=[('Den som åker utanför pisten bör ha lavinsändare, spade och sond och kontrollera lavinprognosen.', 'Naturvårdsverket, lavinprognoser.se; Fjällsäkerhetsrådet', 'årligen')])
