import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tappa-hakan.1', explanation={'sv': 'Att tappa hakan betyder att man blir så förvånad att munnen öppnar sig och man inte kan säga något. Man använder uttrycket om stora överraskningar, både bra och dåliga. Det är vardagligt och används ofta när man berättar något roligt.',
    'ja': '「tappa hakan（あごを{落|お}とす）」は、あまりに{驚|おどろ}いて{口|くち}があき、{何|なに}も{言|い}えなくなることです。よいことにも{悪|わる}いことにも、{大|おお}きな{驚|おどろ}きについて{使|つか}います。くだけた{表現|ひょうげん}で、おもしろい{話|はなし}をするときによく{使|つか}います。'})
fix('s.förbryllad.1', usageNote={'sv': 'Förbryllad är man när man undrar hur något hänger ihop. Förvirrande beskriver det som gör en förvirrad.',
    'ja': '「förbryllad」は、どうなっているのだろうと{首|くび}をかしげている{状態|じょうたい}です。「förvirrande」は{人|ひと}を{混乱|こんらん}させるものを{表|あらわ}します。'},
    synonyms=[{'senseId': 's.snurrig.1', 'relation': 'near'}, {'senseId': 's.ställd.1', 'relation': 'near'}])

reading = ('Ett paket från Japan', [
 'En lördag ringer det på dörren hos familjen. Det är en stor låda från Japan. Aiko blir förbryllad. Hon har inte beställt något, och det står inget namn på lådan.',
 'Mia och Leo blir genast uppspelta. – En överraskning! ropar Leo. De öppnar lådan tillsammans. I den ligger ett gammalt fotoalbum, en kimono och ett brev.',
 'Aiko läser brevet och tappar hakan. Det är från en kusin som hon inte har träffat på trettio år. Kusinen har hittat Aiko på nätet och vill överraska henne.',
 'Först blir det lite förvirring. Vem är kusinen, och hur hittade hon adressen? Men när Aiko tittar i fotoalbumet kan hon inte tro sina ögon. Där finns bilder på henne själv som liten, med kusinen i en trädgård i Osaka.',
 '– Det är så förvånande, säger Aiko med förvåning i rösten. Jag trodde att jag hade glömt henne. Erik ser hur häpen hon är och ger henne en kram. Samma kväll ringer Aiko till Japan.',
 ], [
  ch('q1', 'detail', 'Varför blir Aiko förbryllad när lådan kommer?', ['Hon har inte beställt något.', 'Lådan är tom.', 'Lådan är trasig.', 'Lådan är till grannen.'],
     'Hon har inte beställt något, och det står inget namn på lådan.', 'アイコは{何|なに}も{注文|ちゅうもん}しておらず、{箱|はこ}には{名前|なまえ}もないので{首|くび}をかしげます。'),
  tf('q2', 'detail', 'Barnen blir glada och fulla av energi.', True,
     'Mia och Leo blir genast uppspelta.', 'ミアとレオはすぐにはしゃぎ{始|はじ}めます。'),
  ch('q3', 'detail', 'Vem har skickat lådan?', ['En kusin till Aiko', 'Aikos mamma', 'En vän till Erik', 'Mias lärare'],
     'Det är från en kusin som hon inte har träffat på trettio år.', '30{年|ねん}も{会|あ}っていないいとこから{届|とど}いたものです。'),
  ch('q4', 'usage', 'Vad betyder det att Aiko ”inte kan tro sina ögon”?', ['Hon blir mycket förvånad av det hon ser.', 'Hon ser dåligt utan glasögon.', 'Hon tycker inte om bilderna.', 'Hon är trött.'],
     'Men när Aiko tittar i fotoalbumet kan hon inte tro sina ögon.', 'アルバムを{見|み}て、アイコは{自分|じぶん}の{目|め}を{疑|うたが}うほど{驚|おどろ}きます。'),
  tf('q5', 'inference', 'Aiko vill ha kontakt med kusinen igen.', True,
     'Samma kväll ringer Aiko till Japan.', 'その{夜|よる}、アイコは{日本|にほん}に{電話|でんわ}をかけます。'),
 ])
conv = ('Ni pratar om överraskningar och om när man inte förstår vad som händer.',
 ['Berätta om en gång när du fick en stor överraskning.', 'Tycker du om att överraska andra? Hur?', 'När blev du senast förbryllad?', 'Hur visar man förvåning i Japan och i Sverige?'])
v2(129, 'overraskad-och-forbryllad', 'Överraskad och förbryllad', '{驚|おどろ}きと{当惑|とうわく}',
   'Lär dig berätta om något som förvånade dig och säga när du inte förstår hur något hänger ihop.',
   '{驚|おどろ}いたことについて{話|はな}し、どういうことかわからないときにそれを{伝|つた}えられるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'familj'])
