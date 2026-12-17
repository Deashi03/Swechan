import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Mörka morgnar', [
 'Det är november, och i Luleå är det mörkt både när Karin cyklar till jobbet och när hon cyklar hem. Hennes son Nils är tio år och har börjat cykla till skolan själv.',
 'Nils har en ny cykelhjälm. Karin kontrollerar att den sitter bra, så att den inte åker bak på huvudet. – I Sverige är det hjälmtvång för barn under femton år, säger hon. Men jag har också hjälm, för en huvudskada kan hända vem som helst.',
 'Karins kollega Lena använder en airbaghjälm. Den ser ut som en tjock krage runt halsen. Om hon ramlar blir den stor och full med luft på en sekund och skyddar huvudet.',
 'Nils tycker om mörka kläder, men i mörkret syns de nästan inte alls. Därför har han en självlysande gul väst över jackan. Han har också ett reflexband runt benet och en reflexbricka som hänger på jackan. Bilarna ser honom på långt håll.',
 'En regnig morgon kommer Nils hem efter några minuter. Han har ramlat i en vattenpöl, men han har inte gjort sig illa. Karin torkar hans ansikte med hushållspapper. – Bra att du hade hjälmen på dig, säger hon.'],
 [ch('q1', 'detail', 'Vad kontrollerar Karin på Nils hjälm?', ['Att den sitter bra', 'Att den är ny', 'Att den har rätt färg', 'Att den är självlysande'],
     'Karin kontrollerar att den sitter bra, så att den inte åker bak på huvudet.', 'ヘルメットが{頭|あたま}の{後|うし}ろにずれないよう、ぴったり{合|あ}っているか{確|たし}かめます。'),
  tf('q2', 'detail', 'Alla vuxna i Sverige måste ha hjälm när de cyklar.', False,
     '– I Sverige är det hjälmtvång för barn under femton år, säger hon.', 'ヘルメットの{着用|ちゃくよう}{義務|ぎむ}があるのは15{歳|さい}{未満|みまん}の{子|こ}どもです。'),
  ch('q3', 'usage', 'Hur fungerar en airbaghjälm?', ['Den blir full med luft om man ramlar.', 'Den lyser i mörkret.', 'Man har den på benet.', 'Den sitter på cykeln.'],
     'Om hon ramlar blir den stor och full med luft på en sekund och skyddar huvudet.', '{転|ころ}ぶと{一瞬|いっしゅん}で{空気|くうき}が{入|はい}って{大|おお}きくなり、{頭|あたま}を{守|まも}ります。'),
  ch('q4', 'inference', 'Varför har Nils reflexer och en gul väst?', ['Mörka kläder syns dåligt i mörkret.', 'Det är kallt ute.', 'Skolan säger att det är snyggt.', 'Det regnar ofta.'],
     'Nils tycker om mörka kläder, men i mörkret syns de nästan inte alls.', '{暗|くら}い{色|いろ}の{服|ふく}は{暗闇|くらやみ}でほとんど{見|み}えないので、{反射材|はんしゃざい}や{蛍光|けいこう}のベストをつけます。'),
  tf('q5', 'inference', 'Nils skadar sig inte när han ramlar.', True,
     'Han har ramlat i en vattenpöl, men han har inte gjort sig illa.', '{水|みず}たまりで{転|ころ}びましたが、けがはしていません。')])
conv = ('Ni pratar om att cykla och gå säkert i mörkret.',
 ['Har du hjälm när du cyklar? Varför eller varför inte?', 'Använder du reflexer på vintern?',
  'Vad tycker du om hjälmtvång?', 'Hur gör man för att synas i trafiken i Japan?'])
v4(77, 'hjalm-och-reflex-i-morkret', 'Hjälm och reflex i mörkret', '{暗闇|くらやみ}でのヘルメットと{反射材|はんしゃざい}',
   'Lär dig prata om hur man skyddar huvudet och syns i trafiken under de mörka månaderna.',
   '{暗|くら}い{季節|きせつ}に{頭|あたま}を{守|まも}り、{交通|こうつう}の{中|なか}で{目立|めだ}つ{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'trafik', 'säkerhet'],
   factSources=[('I Sverige måste barn under 15 år ha hjälm när de cyklar.', 'Transportstyrelsen: cykelhjälm', 'årligen')])
