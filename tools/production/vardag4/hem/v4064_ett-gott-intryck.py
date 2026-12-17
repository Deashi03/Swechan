import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Inför intervjun', [
 'På måndag ska Ali på en intervju för ett nytt jobb på en bank. Han vill göra ett gott intryck redan när han kommer in genom dörren. På söndagen går han igenom sina kläder.',
 'Först tittar han på den stora tvätthögen i hörnet. Hans bästa skjorta ligger längst ner. Han tvättar den direkt och hänger den på en galge. Den röda slipsen med stora gula prickar känns olämplig för en bank. Han väljer en mörkblå slips som är mer diskret.',
 'Hans svarta skor av läder har stått i garderoben länge och är hårda. Han tar lite läderfett på en bit bomullsvadd och gnider in det i skorna. Efter en stund börjar lädret mjukna och bli blankt igen.',
 'Det ska regna på måndag. Ali har en jacka av mocka, så han går till affären och köper en impregneringsspray. Han impregnerar jackan ute på balkongen, för lukten från sprayen är stark.',
 'Hans sambo Elin kommer hem från tygaffären med ett tyg till nya gardiner. Hon tittar på honom. – Du ser ut som en riktig bankman, skrattar hon. Nu behöver du bara sova gott.'],
 [ch('q1', 'detail', 'Varför väljer Ali en mörkblå slips?', ['Den röda slipsen passar inte på en bank.', 'Den röda slipsen är smutsig.', 'Elin tycker om blått.', 'Han har ingen annan slips.'],
     'Den röda slipsen med stora gula prickar känns olämplig för en bank.', '{赤|あか}に{黄色|きいろ}の{水玉|みずたま}のネクタイは{銀行|ぎんこう}にはふさわしくないと{感|かん}じたからです。'),
  ch('q2', 'usage', 'Vad betyder det att slipsen är diskret?', ['Den syns inte för mycket.', 'Den är mycket dyr.', 'Den är ny.', 'Den har starka färger.'],
     'Han väljer en mörkblå slips som är mer diskret.', '「diskret」は{目立|めだ}ちすぎない、{控|ひか}えめなという{意味|いみ}です。'),
  tf('q3', 'detail', 'Läderfettet gör skorna mjukare.', True,
     'Efter en stund börjar lädret mjukna och bli blankt igen.', '{保革油|ほかくゆ}を{塗|ぬ}ると、{革|かわ}が{柔|やわ}らかくなり、またつやが{出|で}ます。'),
  ch('q4', 'inference', 'Varför köper Ali en impregneringsspray?', ['Han vill skydda mockajackan mot regnet.', 'Han vill göra skjortan ren.', 'Han vill att skorna ska lukta gott.', 'Han vill byta färg på jackan.'],
     'Det ska regna på måndag.', '{月曜日|げつようび}は{雨|あめ}の{予報|よほう}なので、スエードのジャケットに{防水|ぼうすい}スプレーをかけます。'),
  tf('q5', 'detail', 'Ali impregnerar jackan i vardagsrummet.', False,
     'Han impregnerar jackan ute på balkongen, för lukten från sprayen är stark.', 'スプレーのにおいが{強|つよ}いので、ベランダでかけます。')])
conv = ('Ni pratar om kläder och om att göra ett gott intryck.',
 ['Vad har du på dig på en intervju?', 'Vilka kläder tycker du är olämpliga på jobbet?',
  'Hur sköter du dina skor?', 'Vad ger ett gott intryck i Japan och i Sverige?'])
v4(64, 'ett-gott-intryck', 'Ett gott intryck', 'よい{印象|いんしょう}',
   'Lär dig berätta hur du förbereder kläder och skor för ett viktigt möte och vad som passar och inte passar.',
   '{大事|だいじ}な{面接|めんせつ}などのために{服|ふく}や{靴|くつ}を{準備|じゅんび}する{方法|ほうほう}と、ふさわしいもの、ふさわしくないものについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'skor'])
