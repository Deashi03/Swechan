import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tärningsbägare.1', defSv='En liten kopp som man lägger tärningarna i och skakar innan man slår.',
    usageNote={'sv': 'Man skakar tärningarna i tärningsbägaren och slår sedan ut dem på bordet.',
               'ja': 'サイコロをダイスカップの{中|なか}で{揺|ゆ}すってから、テーブルの{上|うえ}に{振|ふ}り{出|だ}します。'})

reading = ('Yatzy i stugan', [
 'Det regnar, och familjen sitter inne i stugan. Aiko plockar fram fem tärningar, en tärningsbägare och ett poängblock. – Vi spelar yatzy, säger hon. Det är ett tärningsspel som nästan alla i Sverige kan.',
 'Mia börjar. Hon skakar tärningsbägaren och slår alla fem tärningarna. Tre av dem visar sex prickar. – Tre sexor! säger hon. I yatzy får man slå om två gånger, så hon slår om de två andra tärningarna. En sexa till! Mia har tur i dag.',
 'Leo har otur. Han behöver en sexa men slår bara ettor och tvåor. – Det är inte rättvist, säger han. – Det är slumpen, säger Erik. Sannolikheten att slå en sexa är en på sex. Den är lika stor för alla.',
 'Efter yatzy spelar de ett brädspel. Man slår en tärning och flyttar sin pjäs lika många steg som tärningen visar. Leo slår en fyra och flyttar pjäsen fyra steg framåt. Han hamnar på en röd ruta och måste gå tre steg tillbaka. Otur igen!',
 'Till slut ska Aiko räkna ihop poängen i yatzy. Mias summa är högst, så hon vinner. – I Japan spelar många sugoroku på nyår, säger Aiko. Där slår man också en tärning och flyttar en pjäs. Den som först kommer till den sista rutan vinner.',
 ], [
  ch('q1', 'detail', 'Vad plockar Aiko fram?', ['Tärningar, en tärningsbägare och ett poängblock', 'En kortlek och spelpengar', 'Ett spelbräde och spelpjäser', 'Ett timglas och ett regelhäfte'],
     'Aiko plockar fram fem tärningar, en tärningsbägare och ett poängblock.', 'アイコはサイコロ5{個|こ}、ダイスカップ、{得点表|とくてんひょう}を{出|だ}します。'),
  ch('q2', 'usage', 'Vad gör Mia när hon slår om?', ['Hon slår några tärningar en gång till', 'Hon ger tärningarna till Leo', 'Hon räknar ihop poängen', 'Hon flyttar sin pjäs'],
     'I yatzy får man slå om två gånger, så hon slår om de två andra tärningarna.', 'ミアは、6{以外|いがい}の2{個|こ}のサイコロをもう{一度|いちど}{振|ふ}ります。'),
  ch('q3', 'detail', 'Varför måste Leo gå tre steg tillbaka?', ['Han hamnar på en röd ruta', 'Han slår en sexa', 'Han fuskar', 'Han tappar sin pjäs'],
     'Han hamnar på en röd ruta och måste gå tre steg tillbaka.', '{赤|あか}いマスに{止|と}まったからです。'),
  tf('q4', 'detail', 'Mia vinner i yatzy.', True,
     'Mias summa är högst, så hon vinner.', 'ミアの{合計|ごうけい}がいちばん{高|たか}いので、ミアの{勝|か}ちです。'),
  tf('q5', 'inference', 'Erik tycker att Leo har lättare att slå en sexa än de andra.', False,
     'Sannolikheten att slå en sexa är en på sex. Den är lika stor för alla.', '6が{出|で}る{確率|かくりつ}は6{分|ぶん}の1で、{誰|だれ}にとっても{同|おな}じです。'),
 ])
conv = ('Ni spelar ett tärningsspel och pratar om tur och otur.',
 ['Vilka tärningsspel kan du? Hur spelar man dem?', 'Brukar du ha tur eller otur i spel? Berätta.', 'Tycker du mest om spel där slumpen bestämmer eller spel där man måste tänka?', 'Vilka spel spelar man på nyår i Japan?'])
v2(268, 'tarningsspel', 'Tärningsspel', 'サイコロゲーム',
   'Lär dig förklara hur man spelar ett tärningsspel och prata om tur och otur när man spelar.',
   'サイコロゲームの{遊|あそ}び{方|かた}を{説明|せつめい}し、ゲームでの{運|うん}・{不運|ふうん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['spel', 'fritid', 'sällskapsspel'])
