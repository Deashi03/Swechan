import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.buller.1', explanation={
    'sv': 'Buller betyder ljud som är starkt och störande, och som man inte vill höra, till exempel från trafik, flygplan, byggen eller maskiner. Buller kan göra att man sover dåligt och blir trött. I Sverige finns regler för hur mycket buller det får vara vid bostäder och på arbetsplatser. Ordet är lite formellt; i vardagen säger man oväsen.',
    'ja': '「buller」は、{交通|こうつう}・{飛行機|ひこうき}・{工事|こうじ}・{機械|きかい}など、{強|つよ}くて{邪魔|じゃま}な、{聞|き}きたくない{音|おと}のことです。{騒音|そうおん}のせいでよく{眠|ねむ}れなかったり{疲|つか}れたりします。スウェーデンには、{住宅|じゅうたく}や{職場|しょくば}での{騒音|そうおん}の{量|りょう}についての{規則|きそく}があります。{少|すこ}し{改|あらた}まった{言葉|ことば}で、ふだんは「oväsen」と{言|い}います。'})
reading = ('Mormor hör inte som förr', [
 'Oskar hälsar på sin mormor Ingrid varje söndag. Ingrid är över åttio år, och det senaste året har hon börjat höra dåligt. När Oskar frågar något svarar hon ofta på en helt annan fråga.',
 'Först skämtar de om det. – Du har blivit lomhörd, mormor, säger Oskar. – Och du behöver inte skrika, svarar Ingrid. Men de vet båda att det är ett problem. Hon hör inte när telefonen ringer, och tv:n är alltid på högt.',
 'Oskar hjälper henne att boka en tid för att testa hörseln. Efter testet får de veta att hon är hörselskadad, men inte döv. Några veckor senare får hon en hörapparat, och nu hör hon nästan allt igen.',
 'Oskar arbetar själv på ett bygge, där det är mycket buller hela dagen. Han har alltid hörselskydd på jobbet. – Jag vill inte få samma problem som mormor när jag blir gammal, säger han.',
 'Ingrid har en granne som har varit döv hela livet. Grannen pratar med teckenspråk, och nu vill Ingrid lära sig lite av det. – Man är aldrig för gammal för att lära sig något nytt, säger hon.'],
 [ch('q1', 'detail', 'Hur ofta hälsar Oskar på Ingrid?', ['Varje söndag', 'Varje dag', 'En gång om året', 'Varje fredag'],
     'Oskar hälsar på sin mormor Ingrid varje söndag.', 'オスカルは{毎週日曜日|まいしゅうにちようび}に、おばあさんのイングリッドを{訪|たず}ねます。'),
  tf('q2', 'detail', 'Ingrid är döv.', False,
     'Efter testet får de veta att hon är hörselskadad, men inte döv.', 'イングリッドは{聴覚|ちょうかく}に{障害|しょうがい}がありますが、まったく{聞|き}こえないわけではありません。'),
  ch('q3', 'usage', 'Oskar säger att mormor har blivit ”lomhörd”. Hur låter ordet?', ['Vardagligt och lite skämtsamt', 'Mycket formellt', 'Som ett ord från vården', 'Elakt och argt'],
     'Först skämtar de om det.', '「lomhörd」は、{家族|かぞく}の{間|あいだ}でよく{使|つか}う、くだけた{少|すこ}しふざけた{言葉|ことば}です。'),
  ch('q4', 'inference', 'Varför har Oskar hörselskydd på jobbet?', ['Det är mycket buller på bygget', 'Det är kallt ute', 'Han tycker inte om att prata', 'Han lyssnar på musik'],
     'Oskar arbetar själv på ett bygge, där det är mycket buller hela dagen.', 'オスカルの{工事現場|こうじげんば}は、{一日中|いちにちじゅう}{騒音|そうおん}がひどいからです。'),
  tf('q5', 'detail', 'Ingrid vill lära sig lite teckenspråk.', True,
     'Grannen pratar med teckenspråk, och nu vill Ingrid lära sig lite av det.', '{隣|となり}の{人|ひと}は{手話|しゅわ}で{話|はな}すので、イングリッドも{少|すこ}し{習|なら}いたいと{思|おも}っています。')])
conv = ('Ni pratar om hörsel och ljud.',
 ['Var i staden finns det mycket buller där du bor?', 'Har du någon i familjen som hör dåligt? Hur pratar ni med varandra?',
  'När borde man ha hörselskydd, tycker du?', 'Har du sett japanskt eller svenskt teckenspråk? Vad vet du om det?'])
vd(168, 'nar-horseln-blir-samre', 'När hörseln blir sämre', '{耳|みみ}が{聞|き}こえにくくなるとき',
   'Lär dig prata om att höra bra eller dåligt, om starka ljud och om hur man kan skydda öronen.',
   'よく{聞|き}こえることや{聞|き}こえにくいこと、{大|おお}きな{音|おと}、{耳|みみ}を{守|まも}る{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'hörsel', 'ljud'])
