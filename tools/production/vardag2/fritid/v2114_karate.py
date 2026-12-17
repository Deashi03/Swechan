import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ställning.1', defSv='En plats där soldater har ställt upp sig och väntar på fienden.',
    defJa='{兵士|へいし}たちが{陣|じん}を{取|と}って{敵|てき}を{待|ま}つ{場所|ばしょ}。',
    examples=[{'sv': 'Soldaterna hade en stark ställning bakom en flod.', 'ja': '{兵士|へいし}たちは{川|かわ}の{向|む}こうに{強固|きょうこ}な{陣地|じんち}を{構|かま}えていました。'},
              {'sv': 'Soldaterna höll ställningen hela dagen.', 'ja': '{兵士|へいし}たちは{一日中|いちにちじゅう}{陣地|じんち}を{守|まも}りました。'}])
fix('s.handkant.1', defSv='Den yttre sidan av handen, från det minsta fingret ner till handleden.',
    defJa='{小指|こゆび}から{手首|てくび}までの、{手|て}の{外側|そとがわ}の{部分|ぶぶん}。')

reading = ('Saki tränar karate', [
 'Saki är åtta år och har börjat med karate. Hennes mamma Yuki sitter på en bänk och tittar. När Yuki var liten tränade hennes bror karate i Japan, och nu känner hon igen orden kata och kumite.',
 'Träningen börjar med en bugning. Sedan övar barnen grundteknik. De står i en låg ställning med benen brett isär och slår rakt fram med ena handen, medan de drar tillbaka den andra handen till sidan. Efter det övar de sparkar och att blockera ett slag med armen.',
 'Efter en paus går de igenom en kata. Alla gör samma tekniker i samma ordning, som en kamp mot motståndare som inte finns. – I en kata måste man tänka på varje rörelse, säger Markus, som leder träningen.',
 'Till sist övar de kumite två och två. De har handskar och ska stanna slaget precis framför den andra. Det tränar snabbhet. Saki får också visa hur man slår med handkanten mot en mjuk kudde.',
 'Efter träningen berättar Markus att karate kommer från en ö i södra Japan. Vid de olympiska spelen i Tokyo, som hölls 2021, var karate med för första gången, med kata och kumite. – Men det viktigaste är respekt för andra, säger han. Därför slutar vi alltid med en bugning.',
 ], [
  ch('q1', 'detail', 'Hur börjar träningen?', ['Med en bugning', 'Med kumite', 'Med en uppvisning', 'Med en kata'],
     'Träningen börjar med en bugning.', '{練習|れんしゅう}は{礼|れい}から{始|はじ}まります。'),
  ch('q2', 'detail', 'Vad gör barnen med den andra handen när de slår?', ['De drar tillbaka den till sidan', 'De håller den bakom ryggen', 'De slår med den också', 'De blockerar med den'],
     'De står i en låg ställning med benen brett isär och slår rakt fram med ena handen, medan de drar tillbaka den andra handen till sidan.', '{片手|かたて}でまっすぐ{突|つ}き、もう{片方|かたほう}の{手|て}は{横|よこ}に{引|ひ}きます。'),
  ch('q3', 'usage', 'Vad är en kata?', ['Samma tekniker i en bestämd ordning, utan motståndare', 'En match mot en annan person', 'En bugning före träningen', 'En spark mot en kudde'],
     'Alla gör samma tekniker i samma ordning, som en kamp mot motståndare som inte finns.', '{型|かた}は、{決|き}まった{順番|じゅんばん}で{技|わざ}を{行|おこな}う、{見|み}えない{相手|あいて}との{戦|たたか}いのようなものです。'),
  tf('q4', 'inference', 'I kumite ska barnen slå hårt på varandra.', False,
     'De har handskar och ska stanna slaget precis framför den andra.', '{組手|くみて}では、{突|つ}きを{相手|あいて}の{直前|ちょくぜん}で{止|と}めます。'),
  tf('q5', 'detail', 'Karate var med i de olympiska spelen för första gången i Tokyo.', True,
     'Vid de olympiska spelen i Tokyo, som hölls 2021, var karate med för första gången, med kata och kumite.', '2021{年|ねん}の{東京|とうきょう}オリンピックで、{空手|からて}が{初|はじ}めて{種目|しゅもく}になりました。'),
 ])
conv = ('Ni pratar om karate och andra sporter från Japan.',
 ['Har du tränat karate, judo eller en annan sport från Japan?', 'Varför tror du att man bugar i karate?', 'Vad tycker du är viktigast i en kampsport: snabbhet, styrka eller respekt?', 'Vilka japanska sporter är populära i Sverige?'])
v2(114, 'karate', 'Karate', '{空手|からて}',
   'Lär dig berätta hur en karateträning går till och förklara vad kata och kumite är.',
   '{空手|からて}の{練習|れんしゅう}の{流|なが}れを{話|はな}し、{型|かた}と{組手|くみて}が{何|なん}であるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'kampsport'])
