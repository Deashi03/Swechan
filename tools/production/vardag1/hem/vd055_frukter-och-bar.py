import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Frukt på jobbet', [
 'På Saras jobb kommer det en stor låda med frukt varje måndag. I dag finns det bananer, apelsiner, päron och druvor. Alla får ta det de vill ha.',
 'Sara tar en banan, men den är grön. – Den är inte mogen än, säger hennes kollega Yuki. Ta ett päron i stället. Päronen är mjuka och söta.',
 'Yuki skalar en apelsin och delar den med Sara. Sedan lägger hon en bit citron i sitt te.',
 '– I min trädgård växer det körsbär och plommon, berättar Sara. I juli plockar jag körsbär varje kväll. Plommonen blir mogna senare, i augusti.',
 '– I Japan är frukt dyr, särskilt melon, säger Yuki. Man kan ge en fin melon som present. – Här är melon inte så dyr, säger Sara. Men kom hem till mig i juli, så plockar vi körsbär tillsammans!'],
 [ch('q1', 'detail', 'Vilken frukt finns i lådan i dag?', ['Bananer, apelsiner, päron och druvor', 'Bara bananer', 'Körsbär och plommon', 'Melon och citron'],
     'I dag finns det bananer, apelsiner, päron och druvor.', '{今日|きょう}はバナナ、オレンジ、{洋梨|ようなし}、ぶどうがあります。'),
  ch('q2', 'usage', 'Bananen är inte mogen än. Vad betyder det?', ['Den är inte färdig att äta.', 'Den är för söt.', 'Den är gammal.', 'Den är för stor.'],
     'Den är inte mogen än, säger hennes kollega Yuki.', 'まだ{熟|じゅく}していないので、{食|た}べごろではありません。'),
  tf('q3', 'detail', 'Plommonen i Saras trädgård blir mogna i juli.', False,
     'Plommonen blir mogna senare, i augusti.', 'プラムは{後|あと}で、8{月|がつ}に{熟|じゅく}します。'),
  ch('q4', 'detail', 'Vad gör Yuki med citronen?', ['Hon lägger en bit i sitt te.', 'Hon ger den till Sara.', 'Hon skalar den.', 'Hon tar den med hem.'],
     'Sedan lägger hon en bit citron i sitt te.', 'ユキは{紅茶|こうちゃ}にレモンを{一切|ひとき}れ{入|い}れます。'),
  tf('q5', 'inference', 'I Japan kan en melon vara en fin present.', True,
     'Man kan ge en fin melon som present.', '{日本|にほん}では{果物|くだもの}が{高|たか}く、{立派|りっぱ}なメロンを{贈|おく}り{物|もの}にすることがあります。')])
conv = ('Ni pratar om frukt och bär: vilka du tycker om, vad som är vanligt och dyrt i Japan och i Sverige, och om att plocka frukt själv.',
 ['Vilken frukt äter du oftast?', 'Vad kostar frukt i Japan jämfört med i Sverige?',
  'Har du plockat frukt eller bär själv? Var?', 'Hur vet man att en frukt är mogen?'])
vd(55, 'frukter-och-bar', 'Frukter och bär', '{果物|くだもの}とベリー',
   'Lär dig prata om frukt, säga om den är mogen och berätta om frukt som du plockar själv.',
   '{果物|くだもの}について{話|はな}し、{熟|じゅく}しているかどうかを{言|い}い、{自分|じぶん}で{摘|つ}む{果物|くだもの}について{話|はな}せるようになります。',
   'A2', reading, conv, tags=['mat', 'frukt'])
