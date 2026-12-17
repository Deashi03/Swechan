import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.klo.2', examples=[{'sv': 'Krabban tog tag i mitt finger med klon!', 'ja': 'カニがはさみでわたしの{指|ゆび}をはさみました！'}])
fix('s.flodkräfta.1', defSv='Den kräfta som har levt i svenska sjöar och floder sedan länge.',
    defJa='{昔|むかし}からスウェーデンの{湖|みずうみ}や{川|かわ}にすんでいるザリガニ。')
fix('s.mjärde.1', defSv='En sorts korg av nät med en öppning, som man lägger i vattnet med bete i för att fånga kräftor eller fisk.',
    defJa='ザリガニや{魚|さかな}を{捕|と}るために、えさを{入|い}れて{水|みず}に{沈|しず}める、{入|い}り{口|ぐち}のある{網|あみ}のかご。')

reading = ('Djur med skal', [
 'Kräftor, krabbor, hummer och räkor är kräftdjur. De har ett hårt skal, många ben och två långa känselspröt. Många kräftdjur har också två stora klor. Skalet kan inte växa. Därför måste djuret byta skal när det blir större. Då är djuret mjukt och lätt för andra djur att äta, och därför gömmer det sig.',
 'Den svenska flodkräftan har levt i sjöar och floder i tusentals år. Men 1907 kom kräftpesten till Sverige, och den dödade nästan alla flodkräftor. Senare tog man hit signalkräftor från Nordamerika. De dör oftast inte av kräftpesten, men de kan sprida den till flodkräftorna. I dag är flodkräftan mycket ovanlig.',
 'Förr fick man bara fiska kräftor från augusti, och därför har svenskarna kräftskiva i augusti. Man lägger ut mjärdar med bete på kvällen och tar upp dem på morgonen. Kräftorna är mörka när de lever, men blir röda när man kokar dem. Det gäller också hummern.',
 'På västkusten finns hummer, havskräfta och strandkrabba. Barn tycker om att fånga strandkrabbor med ett snöre och lite bete. Krabban går åt sidan, och den håller hårt i betet med klorna.',
 'I de kalla haven runt Antarktis lever krill i mycket stora mängder. Krill är mycket små kräftdjur som liknar räkor. De är mat för fiskar, fåglar och stora valar.',
 ], [
  ch('q1', 'usage', 'Varför måste ett kräftdjur byta skal?', ['För att skalet inte kan växa', 'För att skalet blir rött', 'För att det är augusti', 'För att det ska bli lättare att simma'],
     'Skalet kan inte växa.', '{殻|から}は{大|おお}きくならないので、{体|からだ}が{大|おお}きくなると{殻|から}を{取|と}り{替|か}えなければなりません。'),
  ch('q2', 'detail', 'Vad hände med flodkräftorna efter 1907?', ['Kräftpesten dödade nästan alla', 'De flyttade till havet', 'De blev röda', 'De började äta signalkräftor'],
     'Men 1907 kom kräftpesten till Sverige, and den dödade nästan alla flodkräftor.'.replace(' and ', ' och '), '1907{年|ねん}にザリガニペストがスウェーデンに{入|はい}り、ヨーロッパザリガニはほとんど{死|し}んでしまいました。'),
  tf('q3', 'inference', 'Signalkräftan är en fara för flodkräftan.', True,
     'De dör oftast inte av kräftpesten, men de kan sprida den till flodkräftorna.', 'シグナルザリガニはザリガニペストで{死|し}なないことが{多|おお}いですが、ヨーロッパザリガニにうつすことがあります。'),
  ch('q4', 'detail', 'Varför har svenskarna kräftskiva i augusti?', ['Förr fick man bara fiska kräftor från augusti', 'Kräftorna är röda i augusti', 'Det är varmast i augusti', 'Kräftorna byter skal i augusti'],
     'Förr fick man bara fiska kräftor från augusti, och därför har svenskarna kräftskiva i augusti.', '{昔|むかし}はザリガニ{漁|りょう}が8{月|がつ}からしか{許|ゆる}されていなかったので、8{月|がつ}にザリガニパーティーをします。'),
  tf('q5', 'detail', 'Krill är stora kräftdjur som lever i varma hav.', False,
     'Krill är mycket små kräftdjur som liknar räkor.', 'オキアミはエビに{似|に}たとても{小|ちい}さな{甲殻類|こうかくるい}で、{冷|つめ}たい{海|うみ}にすんでいます。'),
 ])
conv = ('Ni pratar om kräftdjur och om att äta och fånga dem.',
 ['Har du ätit kräftor, krabba eller räkor? Vad tyckte du?', 'Vilka kräftdjur äter man ofta i Japan?', 'Har du varit på en kräftskiva eller vill du gå på en?', 'Har du fångat krabbor eller andra djur vid havet?'])
v2(20, 'kraftdjur', 'Kräftdjur', '{甲殻類|こうかくるい}',
   'Lär dig berätta om kräftor, krabbor och andra kräftdjur i Sverige, hur man fångar dem och varför flodkräftan har blivit ovanlig.',
   'スウェーデンのザリガニやカニなどの{甲殻類|こうかくるい}について、{捕|と}り{方|かた}や、ヨーロッパザリガニが{少|すく}なくなった{理由|りゆう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'djur'])
