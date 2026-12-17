import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.utevistelse.1', explanation={
    'sv': 'Utevistelse är ett ord som förskolor och skolor använder om tiden när barnen är ute. I Sverige är barnen ute nästan varje dag, i regn, snö och kyla. Därför behöver de rätt kläder, till exempel regnjacka, regnbyxor och varma vantar. Många svenskar säger att det inte finns dåligt väder, bara dåliga kläder.',
    'ja': '「utevistelse」は、{保育園|ほいくえん}や{学校|がっこう}で{子|こ}どもたちが{外|そと}にいる{時間|じかん}を{表|あらわ}す{言葉|ことば}です。スウェーデンでは、{雨|あめ}でも{雪|ゆき}でも{寒|さむ}くても、{子|こ}どもたちはほとんど{毎日|まいにち}{外|そと}に{出|で}ます。そのため、レインジャケットやレインパンツ、{暖|あたた}かい{手袋|てぶくろ}など、{適切|てきせつ}な{服|ふく}が{必要|ひつよう}です。「{悪|わる}い{天気|てんき}はない、あるのは{悪|わる}い{服|ふく}だけ」と{言|い}うスウェーデン{人|じん}はたくさんいます。'})
reading = ('Emma börjar på förskolan', [
 'Yuki och Johan bor i Uppsala med sina två barn. Emma är ett och ett halvt år, och lillebror sover fortfarande i en spjälsäng i föräldrarnas sovrum. Nu ska Yuki börja jobba igen, och Emma har fått en plats på en förskola nära hemmet.',
 'I Sverige har alla barn rätt till barnomsorg från ett års ålder. Det är kommunen som ordnar den. Yuki blev glad när hon läste om maxtaxan. – I Japan var det dyrare för min syster, säger hon.',
 'Inskolningen tar en vecka. Första dagen är Johan med hela tiden. En barnskötare som heter Ida leker med Emma och visar henne var hon ska hänga sin jacka. Varje dag stannar Johan lite kortare tid, och på fredagen vinkar Emma glatt till honom när han går.',
 'Förskolan har utevistelse varje dag, även när det regnar. Därför behöver Emma ett regnställ och varma vantar. Hon måste också ha ett ombyte i sin låda, för hon blir ofta blöt i sandlådan.',
 'Nu börjar livspusslet. Vem lämnar på morgonen, vem hämtar, och vem handlar mat? – Alla småbarnsföräldrar har det så här, säger Johans mamma. Det blir lättare med tiden.'],
 [ch('q1', 'detail', 'Var sover lillebror?', ['I en spjälsäng i föräldrarnas sovrum', 'På förskolan', 'I Emmas säng', 'Hos sin mormor'],
     'Emma är ett och ett halvt år, och lillebror sover fortfarande i en spjälsäng i föräldrarnas sovrum.', '{弟|おとうと}はまだ{両親|りょうしん}の{寝室|しんしつ}のベビーベッドで{寝|ね}ています。'),
  tf('q2', 'detail', 'Kommunen ordnar barnomsorgen i Sverige.', True,
     'Det är kommunen som ordnar den.', 'スウェーデンでは{自治体|じちたい}が{保育|ほいく}を{用意|ようい}します。'),
  ch('q3', 'usage', 'Vad är inskolningen?', ['De första dagarna då en förälder är med på förskolan', 'En kurs för föräldrar', 'Det högsta priset för förskolan', 'Barnens tid ute'],
     'Första dagen är Johan med hela tiden.', '{慣|な}らし{保育|ほいく}では、{最初|さいしょ}は{親|おや}がずっといっしょにいて、{子|こ}どもが{少|すこ}しずつ{慣|な}れていきます。'),
  ch('q4', 'inference', 'Varför behöver Emma ett ombyte på förskolan?', ['Hon blir ofta blöt när hon leker.', 'Hon tycker om att byta kläder.', 'Förskolan har inga kläder.', 'Det är kallt inne.'],
     'Hon måste också ha ett ombyte i sin låda, för hon blir ofta blöt i sandlådan.', 'エマは{砂場|すなば}でよくぬれるので、{着替|きが}えが{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Johans mamma tycker att Yuki och Johan har det svårare än andra föräldrar.', False,
     '– Alla småbarnsföräldrar har det så här, säger Johans mamma.', 'ヨハンのお{母|かあ}さんは、{子育|こそだ}て{中|ちゅう}の{親|おや}はみんな{同|おな}じだと{言|い}っています。')])
conv = ('Ni pratar om förskola och om livet med små barn.',
 ['Hur fungerar barnomsorgen i Japan?', 'Vad tycker du om att barnen är ute varje dag, även när det regnar?',
  'Hur får man livspusslet att gå ihop?', 'Hur var din första dag i förskolan eller skolan?'])
v4(194, 'forskola-och-familjeliv', 'Förskola och familjeliv', '{保育園|ほいくえん}と{家庭生活|かていせいかつ}',
   'Lär dig prata om hur förskolan fungerar i Sverige och om vardagen som förälder till små barn.',
   'スウェーデンの{保育園|ほいくえん}のしくみや、{小|ちい}さな{子|こ}どもを{持|も}つ{親|おや}の{毎日|まいにち}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'barn', 'familj'])
