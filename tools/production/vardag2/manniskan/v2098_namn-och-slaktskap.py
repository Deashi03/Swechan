import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.släktskap.1', usageNote={'sv': 'Släktskap är det vanliga ordet för hur man är släkt. Blodsband är släktskap som man är född med. Att härstamma från något betyder att släkten kommer därifrån.',
    'ja': '「släktskap」は、どのように{親戚|しんせき}であるかを{表|あらわ}す{一般的|いっぱんてき}な{言葉|ことば}です。「blodsband」は{生|う}まれつきの{血|ち}のつながりです。「härstamma」は、{一族|いちぞく}がある{場所|ばしょ}などから{来|き}ていることを{表|あらわ}します。'},
    synonyms=[{'senseId': 's.förfader.1', 'relation': 'near'}, {'senseId': 's.ättling.1', 'relation': 'near'}])

reading = ('Annas långa namn', [
 'Anna Maria Lindblom fyller år i maj, men i dag, den 9 december, har hon namnsdag. Hennes kollegor säger grattis, och en av dem har köpt en bulle till henne.',
 'Hennes mellannamn är Maria, efter hennes mormor. – Jag heter efter mormor, och mormor hette efter sin farmor, berättar Anna. Det är vanligt i vår familj att barnen får namn från släkten.',
 'Lindblom är ett gammalt släktnamn på pappas sida. Annas mamma hade ett annat efternamn när hon var ung. Hennes flicknamn var Andersson, men hon tog Lindblom när hon gifte sig.',
 'I dag är Annas mamma ensamstående. Hon och pappa skilde sig för länge sedan, men hon har kvar namnet Lindblom. – Det är ju barnens namn också, säger hon.',
 'På kvällen kommer nära släkt på middag. Annas kusin har med sig en ny pojkvän som undrar hur alla är släkt med varandra. Anna ritar på en servett för att förklara. – Släktskapet i vår familj är inte så lätt, skrattar hon.',
 ], [
  ch('q1', 'detail', 'Vad firar Anna den 9 december?', ['Sin namnsdag', 'Sin födelsedag', 'Sitt bröllop', 'Sitt nya jobb'],
     'Anna Maria Lindblom fyller år i maj, men i dag, den 9 december, har hon namnsdag.', '12{月|がつ}9{日|ここのか}はアンナの{名前|なまえ}の{日|ひ}です。'),
  ch('q2', 'detail', 'Efter vem har Anna fått sitt mellannamn?', ['Efter sin mormor', 'Efter sin mamma', 'Efter sin farmor', 'Efter sin kusin'],
     'Hennes mellannamn är Maria, efter hennes mormor.', 'アンナのミドルネームのマリアは、{祖母|そぼ}にちなんだものです。'),
  ch('q3', 'usage', 'Vad är Annas mammas flicknamn?', ['Andersson', 'Lindblom', 'Maria', 'Anna'],
     'Hennes flicknamn var Andersson, men hon tog Lindblom när hon gifte sig.', 'お{母|かあ}さんの{旧姓|きゅうせい}はアンデションです。'),
  tf('q4', 'detail', 'Annas mamma bor i dag med en ny partner.', False,
     'I dag är Annas mamma ensamstående.', 'アンナのお{母|かあ}さんは{今|いま}パートナーがいません。'),
  tf('q5', 'inference', 'Kusinens pojkvän tycker att det är svårt att förstå familjen.', True,
     'Annas kusin har med sig en ny pojkvän som undrar hur alla är släkt med varandra.', 'いとこの{恋人|こいびと}は、みんながどういう{親戚|しんせき}なのか{不思議|ふしぎ}に{思|おも}っています。'),
 ])
conv = ('Ni pratar om namn och om hur man är släkt med varandra.',
 ['Har du ett mellannamn? Varför fick du det?', 'Heter du efter någon i din släkt?', 'Byter man efternamn när man gifter sig i Japan? Och i Sverige?', 'Vad tycker du om att fira namnsdag?'])
v2(98, 'namn-och-slaktskap', 'Namn och släktskap', '{名前|なまえ}と{親戚関係|しんせきかんけい}',
   'Lär dig berätta om ditt namn, var det kommer ifrån och hur du är släkt med olika personer i familjen.',
   '{自分|じぶん}の{名前|なまえ}とその{由来|ゆらい}、そして{家族|かぞく}のいろいろな{人|ひと}とどういう{親戚|しんせき}なのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'namn'],
   factSources=[('Anna har namnsdag den 9 december i den svenska almanackan.', 'Svenska Akademiens namnlängd', 'aldrig')])
